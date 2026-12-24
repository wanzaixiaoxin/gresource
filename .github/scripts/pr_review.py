#!/usr/bin/env python3
"""Validate data/assets.json, generated outputs, and collect added URLs for lychee."""

import json
import os
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/assets.json"

VALID_LICENSES = {
    "CC0", "CC-BY", "CC-BY 3.0", "CC-BY-SA / GPL", "Public domain", "MIT",
    "Open source", "Pixabay", "Custom", "Mixed", "Free", "Free quota", "N/A",
}
VALID_COLUMNS = {"repo", "ai", "site", "font2", "pack", "tool"}
IGNORE_SUBSTRINGS = (
    "img.shields.io",
    "avatars.githubusercontent.com",
    "github.com/wanzaixiaoxin/gresource/actions",
    "github.com/wanzaixiaoxin/gresource/pulls",
)
URL_RE = re.compile(r"https?://[^\s\)\]>\"'\\|,]+")


def is_trackable(url):
    return not any(part in url for part in IGNORE_SUBSTRINGS)


def extract_urls(text):
    return {u.rstrip(".,;，。；") for u in URL_RE.findall(text) if is_trackable(u)}


def parse_added_lines(diff_text):
    added = []
    current_file = None
    new_line = 0
    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:]
        elif line.startswith("@@"):
            match = re.search(r"\+(\d+)(?:,(\d+))?", line)
            new_line = int(match.group(1)) if match else 0
        elif line.startswith("+") and not line.startswith("+++"):
            added.append((current_file, new_line, line[1:]))
            new_line += 1
        elif line.startswith(" ") and not line.startswith("---"):
            new_line += 1
    return added


def validate_data(raw):
    errors = []
    if not isinstance(raw, dict):
        return ["- `data/assets.json` 顶层必须是对象"]
    for key in ("version", "updated", "categories", "resources"):
        if key not in raw:
            errors.append(f"- `data/assets.json` 缺少字段 `{key}`")
    if errors:
        return errors

    categories = raw["categories"]
    resources = raw["resources"]
    if not isinstance(categories, list) or not isinstance(resources, list):
        return ["- `categories` 与 `resources` 必须是数组"]

    cat_ids = set()
    for cat in categories:
        cid = cat.get("id")
        if not cid or cid in cat_ids:
            errors.append(f"- 分类 id 缺失或重复：`{cid}`")
        cat_ids.add(cid)
        if cat.get("columns") not in VALID_COLUMNS:
            errors.append(f"- 分类 `{cid}` 的 columns 非法：`{cat.get('columns')}`")
        for lang in ("zh", "en"):
            if not cat.get(f"title_{lang}"):
                errors.append(f"- 分类 `{cid}` 缺少 title_{lang}")

    seen_ids = set()
    seen_cat_urls = set()
    required = ("id", "category", "name", "url", "license",
                "license_label", "commercial", "attribution", "desc_zh")
    for i, res in enumerate(resources):
        tag = f"resources[{i}]"
        for field in required:
            if field not in res:
                errors.append(f"- `{tag}` 缺少字段 `{field}`")
        if len(errors) > 50:
            break
        rid = res.get("id")
        if rid in seen_ids:
            errors.append(f"- `{tag}` id 重复：`{rid}`")
        seen_ids.add(rid)
        if res.get("category") not in cat_ids:
            errors.append(f"- `{tag}` category 未定义：`{res.get('category')}`")
        key = (res.get("category"), res.get("url"))
        if key in seen_cat_urls:
            errors.append(f"- `{tag}` 同分类下 URL 重复：`{res.get('url')}`")
        seen_cat_urls.add(key)
        url = res.get("url", "")
        if not isinstance(url, str) or not url.startswith("https://"):
            errors.append(f"- `{tag}` url 必须以 https:// 开头：`{url}`")
        if res.get("license") not in VALID_LICENSES:
            errors.append(f"- `{tag}` license 未归一化：`{res.get('license')}`")
        for field in ("commercial", "attribution"):
            if res.get(field) not in (True, False, None):
                errors.append(f"- `{tag}` {field} 必须为布尔值或 null")
        if not isinstance(res.get("desc_zh"), str) or not res["desc_zh"].strip():
            errors.append(f"- `{tag}` desc_zh 不能为空")
        for optional in ("name_en", "desc_en"):
            if optional in res and not isinstance(res[optional], str):
                errors.append(f"- `{tag}` {optional} 必须是字符串（可省略）")
        label = res.get("license_label")
        if not isinstance(label, dict) or not label.get("zh"):
            errors.append(f"- `{tag}` license_label 至少需包含 zh")
        entry_type = res.get("type")
        if entry_type is not None and (not isinstance(entry_type, dict) or not entry_type.get("zh")):
            errors.append(f"- `{tag}` type 若提供需至少包含 zh")

    by_id = {r.get("id"): r for r in resources}
    curated = raw.get("curated_cc0", [])
    if not isinstance(curated, list):
        errors.append("- `curated_cc0` 必须是数组")
    else:
        for rid in curated:
            if rid not in by_id:
                errors.append(f"- `curated_cc0` 含未知 id：`{rid}`")
            elif by_id[rid].get("license") != "CC0":
                errors.append(f"- `curated_cc0` 条目非 CC0：`{rid}`")
    return errors


def main():
    base_sha = os.environ.get("BASE_SHA", "HEAD~1")
    head_sha = os.environ.get("HEAD_SHA", "HEAD")

    errors = []
    try:
        raw = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        errors.extend(validate_data(raw))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"- `data/assets.json` 解析失败：{exc}")

    diff = subprocess.run(
        ["git", "diff", "--unified=0", base_sha, head_sha],
        cwd=ROOT, capture_output=True, encoding="utf-8", check=True,
    ).stdout
    added = parse_added_lines(diff)
    added_urls = sorted({u for _, _, line in added for u in extract_urls(line)})
    (ROOT / "added-links.txt").write_text(
        "\n".join(added_urls) + ("\n" if added_urls else ""), encoding="utf-8"
    )

    structure_failed = bool(errors)
    report = [
        "### 数据源校验",
        "",
        f"- **data/assets.json Schema**：{'❌ 发现问题' if errors else '✅ 通过'}",
        "- **中英 README / 筛选页 / JSON API**：由 CI 在合并后自动生成，无需手动同步",
        "- **单语投稿**：只需填写 `desc_zh`，`desc_en` 可留空",
        f"- **本次新增外部链接**：{len(added_urls)} 条",
    ]
    if errors:
        report.extend(["", "**需要修改的问题：**", ""] + errors[:60])

    (ROOT / "pr-review-report.md").write_text("\n".join(report) + "\n", encoding="utf-8")

    output_path = os.environ.get("GITHUB_OUTPUT")
    outputs = f"structure_failed={'true' if structure_failed else 'false'}\nhas_links={'true' if added_urls else 'false'}\n"
    if output_path:
        with open(output_path, "a", encoding="utf-8") as f:
            f.write(outputs)
    else:
        print(outputs)

    print("\n".join(report))


if __name__ == "__main__":
    main()
