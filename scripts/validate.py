#!/usr/bin/env python3
"""Zero-dependency validator for SkillsHub-Muse (Python 3 stdlib only)."""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_FILES = sorted(
    [
        ".agents/skills/accessibility-audit/SKILL.md",
        ".agents/skills/design-extraction/SKILL.md",
        ".agents/skills/design-system/SKILL.md",
        ".agents/skills/design-system/references/design-md-spec.md",
        ".agents/skills/frontend-design/SKILL.md",
        ".agents/skills/image-prompting/SKILL.md",
        ".agents/skills/modern-web/SKILL.md",
        ".agents/skills/prompt-enhancement/SKILL.md",
        ".agents/skills/video-prompting/SKILL.md",
        ".github/workflows/validate.yml",
        ".gitignore",
        "AGENTS.md",
        "CATALOG.md",
        "CHANGELOG.md",
        "GOVERNANCE.md",
        "INSTALL.md",
        "LICENSE",
        "NOTICE",
        "README.md",
        "examples/demo-project/AGENTS.md",
        "examples/demo-project/DESIGN.md",
        "references/atmospheric-glass.md",
        "references/google-ai-visual-identity.md",
        "references/responsive-design.md",
        "scripts/validate.py",
        "templates/DESIGN.template.md",
        "templates/SKILL.template.md",
        "tests/ACCEPTANCE-TESTS.md",
        "tests/INVOCATION-TESTS.md",
    ]
)

SKILLS = sorted(
    [
        "accessibility-audit",
        "design-extraction",
        "design-system",
        "frontend-design",
        "image-prompting",
        "modern-web",
        "prompt-enhancement",
        "video-prompting",
    ]
)

EXCLUDED_TOP_DIRS = {".git", "node_modules"}
ALLOWED_STATUSES = {"مرشحة", "قيد الدراسة", "قيد الاختبار", "معتمدة"}
FRONTMATTER_RE = re.compile(r"\A---\n(.*?)\n---", re.DOTALL)
MD_LINK_RE = re.compile(r"\]\(([^)#]+)(?:#[^)]*)?\)")
BARE_MUSE_RE = re.compile(r"(?<!SkillsHub-)(?<!github\.com/)\bMuse\b(?! Code)", re.UNICODE)


def collect_repo_entries() -> tuple[list[str], list[str]]:
    files: list[str] = []
    empty_dirs: list[str] = []
    for current, dirs, filenames in os.walk(ROOT):
        rel_dir = Path(current).relative_to(ROOT)
        if rel_dir == Path("."):
            dirs[:] = [d for d in dirs if d not in EXCLUDED_TOP_DIRS]
        # Skip __pycache__ only if accidentally created during local runs? No, report it loudly.
        if not dirs and not filenames and rel_dir != Path("."):
            empty_dirs.append(rel_dir.as_posix())
        for name in filenames:
            rel_file = (rel_dir / name).as_posix() if rel_dir != Path(".") else name
            files.append(rel_file)
    return sorted(files), sorted(empty_dirs)


def check_a_closed_list(files: list[str]) -> list[str]:
    errs: list[str] = []
    extra = sorted(set(files) - set(EXPECTED_FILES))
    missing = sorted(set(EXPECTED_FILES) - set(files))
    if len(files) != len(EXPECTED_FILES):
        errs.append(f"File count mismatch: found {len(files)}, expected {len(EXPECTED_FILES)}")
    if extra:
        errs.append(f"Unexpected extra files: {', '.join(extra)}")
    if missing:
        errs.append(f"Missing required files: {', '.join(missing)}")
    return errs


def check_b_frontmatter() -> list[str]:
    errs: list[str] = []
    skills_root = ROOT / ".agents" / "skills"
    if not skills_root.is_dir():
        return [".agents/skills directory does not exist"]
    found = sorted(p.name for p in skills_root.iterdir() if p.is_dir())
    if found != SKILLS:
        errs.append(f"Skill directories mismatch: found {found}, expected {SKILLS}")
    for skill in SKILLS:
        skill_file = skills_root / skill / "SKILL.md"
        if not skill_file.is_file():
            errs.append(f"Missing {skill_file.relative_to(ROOT)}")
            continue
        text = skill_file.read_text(encoding="utf-8")
        match = FRONTMATTER_RE.match(text)
        if not match:
            errs.append(f"{skill}: missing or malformed YAML frontmatter")
            continue
        fm = match.group(1)
        name_match = re.search(r"^name:\s*(\S+)\s*$", fm, re.MULTILINE)
        if not name_match:
            errs.append(f"{skill}: frontmatter missing 'name'")
        elif name_match.group(1) != skill:
            errs.append(f"{skill}: frontmatter name '{name_match.group(1)}' != folder '{skill}'")
        if not re.search(r"^description:\s*", fm, re.MULTILINE):
            errs.append(f"{skill}: frontmatter missing 'description'")
    return errs


def check_c_relative_links(files: list[str]) -> list[str]:
    errs: list[str] = []
    for rel in files:
        if not rel.endswith(".md"):
            continue
        full = ROOT / rel
        text = full.read_text(encoding="utf-8")
        for target in MD_LINK_RE.findall(text):
            target = target.strip()
            if not target or re.match(r"^(https?|mailto|tel):", target):
                continue
            resolved = (full.parent / target).resolve()
            if not resolved.exists():
                errs.append(f"{rel}: broken relative link -> {target}")
    return errs


def check_d_skill_self_containment() -> list[str]:
    errs: list[str] = []
    for skill in SKILLS:
        skill_dir = (ROOT / ".agents" / "skills" / skill).resolve()
        for md_file in sorted(skill_dir.rglob("*.md")):
            rel = md_file.relative_to(ROOT).as_posix()
            text = md_file.read_text(encoding="utf-8")
            # Any relative markdown link escaping the skill directory
            for target in MD_LINK_RE.findall(text):
                target = target.strip()
                if not target or re.match(r"^(https?|mailto|tel):", target):
                    continue
                resolved = (md_file.parent / target).resolve()
                try:
                    resolved.relative_to(skill_dir)
                except ValueError:
                    errs.append(f"{rel}: link escapes skill directory -> {target}")
            # Any explicit parent traversal path outside skill directory
            for bad_match in re.finditer(r"(?:\.\./)+[^\s)`\"']*", text):
                errs.append(f"{rel}: external path traversal found -> {bad_match.group(0)}")
    return errs


def check_e_no_claude(files: list[str]) -> list[str]:
    errs: list[str] = []
    if (ROOT / ".claude").exists():
        errs.append("Forbidden directory exists: .claude")
    for rel in files:
        low = rel.lower()
        if "/.claude/" in f"/{low}" or low.endswith("claude.md"):
            errs.append(f"Forbidden path exists: {rel}")
    return errs


def check_f_no_bare_muse_target(files: list[str]) -> list[str]:
    errs: list[str] = []
    exempt_files = {"CATALOG.md", "NOTICE", "scripts/validate.py"}
    for rel in files:
        if rel in exempt_files or not rel.endswith(".md"):
            continue
        lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(lines, start=1):
            # Ignore historical/meta check lines in CHANGELOG/ACCEPTANCE-TESTS that quote the rule itself
            if rel in {"tests/ACCEPTANCE-TESTS.md", "CHANGELOG.md"} and (
                "بصيغته القديمة" in line
                or "هجرة" in line
                or "فحص" in line
                or "صفر إحالة" in line
                or "No bare 'Muse' target" in line
            ):
                continue
            if BARE_MUSE_RE.search(line):
                errs.append(f"{rel}:{idx}: bare 'Muse' target reference -> {line.strip()[:100]}")
    return errs


def extract_statuses(doc_path: Path) -> dict[str, str]:
    statuses: dict[str, str] = {}
    for line in doc_path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| `"):
            continue
        m = re.match(r"^\|\s*`([a-z0-9-]+)`\s*\|", line)
        if not m or m.group(1) not in SKILLS:
            continue
        found = [st for st in ALLOWED_STATUSES if f"`{st}`" in line]
        if len(found) == 1:
            statuses[m.group(1)] = found[0]
        else:
            statuses[m.group(1)] = f"INVALID({found})"
    return statuses


def check_g_status_consistency() -> list[str]:
    errs: list[str] = []
    cat = extract_statuses(ROOT / "CATALOG.md")
    rdm = extract_statuses(ROOT / "README.md")
    acc = extract_statuses(ROOT / "tests" / "ACCEPTANCE-TESTS.md")
    for skill in SKILLS:
        vals = {
            "CATALOG.md": cat.get(skill),
            "README.md": rdm.get(skill),
            "tests/ACCEPTANCE-TESTS.md": acc.get(skill),
        }
        unique = set(vals.values())
        if len(unique) != 1 or None in unique or any(str(v).startswith("INVALID") for v in unique):
            errs.append(f"{skill}: status mismatch across docs -> {vals}")
    return errs


def check_h_no_empty(files: list[str], empty_dirs: list[str]) -> list[str]:
    errs: list[str] = []
    for rel in files:
        content = (ROOT / rel).read_text(encoding="utf-8")
        if not content.strip():
            errs.append(f"Empty file: {rel}")
    for d in empty_dirs:
        errs.append(f"Empty directory: {d}")
    return errs


def main() -> int:
    files, empty_dirs = collect_repo_entries()
    checks = [
        ("a) Closed list (29 exact files)", check_a_closed_list(files)),
        ("b) Skill frontmatter & folder match", check_b_frontmatter()),
        ("c) Internal relative markdown links", check_c_relative_links(files)),
        ("d) Skill self-containment (no escaping refs)", check_d_skill_self_containment()),
        ("e) No .claude directory or CLAUDE.md files", check_e_no_claude(files)),
        ("f) No bare 'Muse' target outside source notices", check_f_no_bare_muse_target(files)),
        ("g) Skill status consistency across docs", check_g_status_consistency()),
        ("h) No empty files or empty directories", check_h_no_empty(files, empty_dirs)),
    ]

    failed = False
    print("SkillsHub-Muse Validation Report")
    print("=" * 40)
    for label, errors in checks:
        if errors:
            failed = True
            print(f"[FAIL] {label}")
            for err in errors:
                print(f"       - {err}")
        else:
            print(f"[PASS] {label}")

    print("=" * 40)
    if failed:
        print("RESULT: FAILED")
        return 1
    print(f"RESULT: PASSED ({len(files)} files verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
