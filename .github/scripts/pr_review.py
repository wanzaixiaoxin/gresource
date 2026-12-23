import os
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

FILES = ("README.md", "README.en.md")
IGNORE_SUBSTRINGS = (
    "img.shields.io",
    "avatars.githubusercontent.com",
    "github.com/wanzaixiaoxin/gresource/actions",
    "github.com/wanzaixiaoxin/gresource/pulls",
)
URL_RE = re.compile(r"https?://[^\s\)\]>\"'\|]+")


def is_trackable(url):
    url = url.rstrip(".,;，。；")
    return not any(part in url for part in IGNORE_SUBSTRINGS)


def extract_urls(text):
    return {u.rstrip(".,;，。；") for u in URL_RE.findall(text) if is_trackable(u)}


def parse_added_lines(diff_text):
    added = {name: [] for name in FILES}
    current_file = None
    new_line = 0
    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:]
            if current_file not in added:
                current_file = None
        elif line.startswith("@@"):
            match = re.search(r"\+(\d+)(?:,(\d+))?", line)
            new_line = int(match.group(1)) if match else 0
        elif line.startswith("+") and not line.startswith("+++"):
            if current_file:
                added[current_file].append((new_line, line[1:]))
            new_line += 1
        elif line.startswith(" ") and not line.startswith("---"):
            new_line += 1
    return added


def find_table_errors(text, filename):
    errors = []
    in_table = False
    expected_cols = None
    for lineno, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("|"):
            cols = len(stripped.strip("|").split("|"))
            if not in_table:
                in_table = True
                expected_cols = cols
            elif cols != expected_cols:
                errors.append(
                    f"- `{filename}:{lineno}` 表格列数不一致（该行 {cols} 列，表头 {expected_cols} 列）：`{stripped[:80]}`"
                )
        else:
            in_table = False
            expected_cols = None
    return errors


def main():
    base_sha = os.environ.get("BASE_SHA", "HEAD~1")
    head_sha = os.environ.get("HEAD_SHA", "HEAD")
    root = Path(__file__).resolve().parents[2]

    diff = subprocess.run(
        ["git", "diff", "--unified=0", base_sha, head_sha, "--", *FILES],
        cwd=root, capture_output=True, encoding="utf-8", check=True,
    ).stdout
    added = parse_added_lines(diff)

    errors = []
    warnings = []

    for name in FILES:
        content = (root / name).read_text(encoding="utf-8")
        errors.extend(find_table_errors(content, name))

    all_urls = {
        name: extract_urls((root / name).read_text(encoding="utf-8"))
        for name in FILES
    }
    added_urls = {
        name: {u for _, line in added[name] for u in extract_urls(line)}
        for name in FILES
    }

    zh_name, en_name = FILES
    for url in sorted(added_urls[zh_name] - all_urls[en_name]):
        errors.append(f"- 链接 `{url}` 只在 `README.md` 中新增，未同步到 `README.en.md`")
    for url in sorted(added_urls[en_name] - all_urls[zh_name]):
        errors.append(f"- 链接 `{url}` 只在 `README.en.md` 中新增，未同步到 `README.md`")

    for url in sorted((added_urls[zh_name] | added_urls[en_name])):
        zh_count = (root / zh_name).read_text(encoding="utf-8").count(url)
        if zh_count > 1:
            warnings.append(f"- 链接 `{url}` 在 `README.md` 中出现了 {zh_count} 次，请确认是否为重复收录")

    added_lines_text = {name: "\n".join(line for _, line in added[name]) for name in FILES}
    lychee_urls = sorted(
        (extract_urls(added_lines_text[zh_name]) | extract_urls(added_lines_text[en_name]))
    )
    (root / "added-links.txt").write_text("\n".join(lychee_urls) + ("\n" if lychee_urls else ""), encoding="utf-8")

    structure_failed = bool(errors)
    report = [
        "### 格式与同步检查",
        "",
        f"- **表格格式**：{'❌ 发现问题' if any('表格列数' in e for e in errors) else '✅ 通过'}",
        f"- **中英文链接同步（本次新增）**：{'❌ 发现问题' if any('未同步到' in e for e in errors) else '✅ 通过'}",
    ]
    if errors:
        report.extend(["", "**需要修改的问题：**", ""] + errors)
    if warnings:
        report.extend(["", "**提示（不阻断合并）：**", ""] + warnings)

    (root / "pr-review-report.md").write_text("\n".join(report) + "\n", encoding="utf-8")

    output_path = os.environ.get("GITHUB_OUTPUT")
    outputs = f"structure_failed={'true' if structure_failed else 'false'}\nhas_links={'true' if lychee_urls else 'false'}\n"
    if output_path:
        with open(output_path, "a", encoding="utf-8") as f:
            f.write(outputs)
    else:
        print(outputs)

    print("\n".join(report))


if __name__ == "__main__":
    main()
