#!/usr/bin/env python3
"""Validate a Hermes skill directory. Usage: python validate_skill.py <skill_dir>
Exit 0 = all hard checks pass. Warnings are non-fatal but reported.
No third-party deps (yaml parsed manually for the subset used here)."""
import csv, io, math, re, sys
from pathlib import Path

def parse_frontmatter(text):
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, "missing opening ---"
    end = text.find("\n---", 3)
    if end < 0:
        return None, "missing closing ---"
    fm = {}
    for line in text[3:end].splitlines():
        if not line.strip() or line[0] in " \t":
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            fm[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return fm, None

def main():
    root = Path(sys.argv[1]).resolve()
    errors, warnings, notes = [], [], []
    if not (root / "SKILL.md").is_file():
        print("FAIL: no SKILL.md in", root); return 1
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    fm, err = parse_frontmatter(text)
    if err: errors.append(f"frontmatter: {err}")
    else:
        for k in ("name", "description", "version", "license", "platforms"):
            if k not in fm or not fm[k]: errors.append(f"frontmatter missing/empty: {k}")
        if fm.get("name") and fm["name"] != root.name:
            errors.append(f"name {fm.get('name')!r} != directory {root.name!r}")
        if fm.get("version") and not re.fullmatch(r"\d+\.\d+\.\d+", fm["version"]):
            errors.append(f"version not semver: {fm.get('version')!r}")
        if fm.get("description") and len(fm["description"]) < 40:
            warnings.append("description suspiciously short (<40 chars)")
        if "metadata:" not in text: warnings.append("no metadata: block")
        if "tags:" not in text: warnings.append("no tags in metadata")
        notes.append(f"frontmatter: name={fm.get('name')} version={fm.get('version')} license={fm.get('license')} platforms={fm.get('platforms')}")

    # related_skills existence (siblings under skills/, possibly nested by category
    # or under plugins/ — search by leaf directory name recursively)
    def find_skill(name):
        for base in (root.parent, root.parent.parent / "plugins"):
            if base.is_dir():
                for d in base.rglob(name):
                    if d.is_dir() and (d / "SKILL.md").is_file():
                        return d
        return None
    m = re.search(r"related_skills:\s*\[([^\]]*)\]", text)
    if m:
        for name in [x.strip() for x in m.group(1).split(",") if x.strip()]:
            found = find_skill(name)
            (notes if found else warnings).append(f"related_skill {name}: {'present (' + str(found.relative_to(root.parent.parent)) + ')' if found else 'NOT FOUND'}")

    # internal file refs: backticked `references/...` / `templates/...` and markdown links
    ref_re = re.compile(r"(?:`|\]\()((?:references|templates|examples)/[^\s`\)#]+)")
    seen, missing = set(), []
    for p in sorted(root.rglob("*.md")):
        for rel in ref_re.findall(p.read_text(encoding="utf-8")):
            if rel in seen: continue
            seen.add(rel)
            if not (root / rel).exists():  # files and directories both count
                missing.append(f"{p.relative_to(root)} -> {rel}")
    if missing: errors.extend(f"broken internal ref: {x}" for x in missing)
    notes.append(f"internal refs checked: {len(seen)} unique, missing: {len(missing)}")

    # required top-level files
    for req in ("README.md", "LICENSE", "CHANGELOG.md", "THIRD_PARTY_NOTICES.md"):
        (notes if (root/req).is_file() else errors).append(f"{req}: {'present' if (root/req).is_file() else 'MISSING'}")

    # reference skeleton: eight required headings
    required = ["## 职责", "## 典型交付物", "## 工作流程", "## 模板", "## 常见坑", "## 质量标准", "## 协作接口", "## 来源"]
    for p in sorted((root/"references").glob("*.md")):
        body = p.read_text(encoding="utf-8")
        miss = [h for h in required if h not in body]
        if miss: errors.append(f"{p.name} missing skeleton headings: {miss}")
        if not body.strip(): errors.append(f"{p.name} empty")
        notes.append(f"{p.name}: {len(body.splitlines())} lines, skeleton {'OK' if not miss else 'INCOMPLETE'}")

    # SKILL.md routing table targets
    for rel in sorted(set(re.findall(r"`((?:references|templates)/[^\`]+\.md)`", text))):
        if not (root/rel).is_file(): errors.append(f"SKILL.md routing target missing: {rel}")

    # numerical-table.csv parse + recompute
    csv_path = root/"templates"/"numerical-table.csv"
    if csv_path.is_file():
        rows = list(csv.DictReader(io.StringIO(csv_path.read_text(encoding="utf-8"))))
        notes.append(f"numerical-table.csv: {len(rows)} data rows, fields={list(rows[0].keys()) if rows else []}")
        by = {(r["id"], r["level_or_key"]): r for r in rows}
        def approx(a, b, tol=0.05): return abs(a-b) <= tol
        if ("STAT_STR","20") in by:
            got = float(by[("STAT_STR","20")]["base_value"])
            exp = 100 * (1.08 ** 19)
            notes.append(f"STAT_STR Lv20: table={got} recomputed={exp:.2f}")
            if not approx(got, exp): errors.append(f"STAT_STR Lv20 mismatch {got} vs {exp:.2f}")
        if ("DROP_CHEST","1") in by:
            exp = 1 - (1-0.05)**10
            notes.append(f"DROP_CHEST p=0.05,n=10 recomputed P(>=1)={exp*100:.2f}% (skill claims 40.13%)")
            if not approx(exp*100, 40.13, 0.01): errors.append("drop probability recompute mismatch")
        ids = [r["id"] for r in rows]
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        undocumented = [i for i in dupes if not all("验算行" in r["notes"] or r["level_or_key"] == "1" for r in rows if r["id"] == i)]
        if undocumented: warnings.append(f"duplicate csv ids without 验算行 annotation: {undocumented}")
        elif dupes: notes.append(f"duplicate csv ids are documented 验算行: {dupes}")
        for r in rows:
            if not r["formula"].strip() or not r["unit"].strip():
                errors.append(f"csv row {r.get('id')} missing formula/unit")
    else:
        errors.append("templates/numerical-table.csv missing")

    # hygiene
    for p in sorted(root.rglob("*.md")):
        body = p.read_text(encoding="utf-8")
        if re.search(r"^\s*(TODO|FIXME|TBD)\b", body, re.M):
            warnings.append(f"{p.relative_to(root)} contains TODO/FIXME/TBD line")
        if "未核实" in body: notes.append(f"{p.relative_to(root)}: marks 未核实 ({body.count('未核实')}x)")
    empty = [str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.stat().st_size == 0]
    if empty: errors.append(f"empty files: {empty}")

    print(f"== {root} ==")
    for n in notes: print("  note:", n)
    for w in warnings: print("  WARN:", w)
    for e in errors: print("  ERROR:", e)
    print(f"RESULT: {'PASS' if not errors else 'FAIL'} ({len(errors)} errors, {len(warnings)} warnings)")
    return 0 if not errors else 1

if __name__ == "__main__":
    sys.exit(main())
