#!/usr/bin/env python3
"""Generate bilingual READMEs and the standalone filterable web index from data/assets.json.

Usage: python3 scripts/build.py [--check]
  --check  exit non-zero if generated outputs differ from committed files (used by CI)
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/assets.json"
BEGIN = "<!-- BEGIN:GENERATED -->"
END = "<!-- END:GENERATED -->"
CURATED_BEGIN = "<!-- BEGIN:CURATED -->"
CURATED_END = "<!-- END:CURATED -->"

SHORT_CAT = {
    "all-in-one": ("综合素材", "All-in-one"),
    "2d": ("2D 精灵", "2D art"),
    "3d": ("3D 模型", "3D models"),
    "textures": ("贴图材质", "Textures"),
    "sfx": ("音效", "Audio"),
    "music": ("音乐", "Music"),
    "icons": ("UI / 图标", "UI / Icons"),
    "fonts": ("字体", "Fonts"),
    "kenney-packs": ("Kenney 精选", "Kenney pack"),
}

PARENTS = {
    "ai": {
        "emoji": "🤖",
        "title_zh": "AI Agent / MCP 工具",
        "title_en": "AI Agent / MCP Tools",
        "intro_zh": "让 AI Agent（Claude Code / Cursor / Codex 等）直接搜索或生成游戏素材的项目：",
        "intro_en": "Projects that let AI agents (Claude Code / Cursor / Codex, etc.) search or generate game assets:",
    },
    "audio": {
        "emoji": "🔊",
        "title_zh": "音频（音效 / 音乐）",
        "title_en": "Audio (SFX / Music)",
        "intro_zh": None,
        "intro_en": None,
    },
}

RENDER = {
    "index-repos": {"emoji": "📚", "level": 2, "parent": None},
    "ai-search": {"emoji": "", "level": 3, "parent": "ai"},
    "ai-generate": {"emoji": "", "level": 3, "parent": "ai"},
    "all-in-one": {"emoji": "🎯", "level": 2, "parent": None},
    "kenney-packs": {"emoji": "⭐", "level": 3, "parent": None},
    "2d": {"emoji": "🖼️", "level": 2, "parent": None},
    "3d": {"emoji": "🧊", "level": 2, "parent": None},
    "textures": {"emoji": "🧱", "level": 2, "parent": None},
    "sfx": {"emoji": "", "level": 3, "parent": "audio"},
    "music": {"emoji": "", "level": 3, "parent": "audio"},
    "icons": {"emoji": "🎯", "level": 2, "parent": None},
    "fonts": {"emoji": "🔤", "level": 2, "parent": None},
    "tools": {"emoji": "🛠️", "level": 2, "parent": None},
}

NOTES = {
    "ai-generate": {
        "zh": "⚠️ AI 生成素材的版权归属因平台而异，商用前请确认对应平台的服务条款。",
        "en": "⚠️ Copyright of AI-generated assets varies by platform — check the provider's terms before commercial use.",
    },
    "kenney-packs": {
        "zh": "📦 也可以下载 [All-in-1 整合包（itch.io）](https://kenney.itch.io/kenney-game-assets-1)，或到 [Kenney 素材总览](https://kenney.nl/assets) 按分类浏览全部 4 万+ 素材。",
        "en": "📦 Grab the [All-in-1 bundle (itch.io)](https://kenney.itch.io/kenney-game-assets-1), or browse all 40k+ assets at the [Kenney assets overview](https://kenney.nl/assets).",
    },
}

HEADERS = {
    "repo": (["仓库", "⭐ Stars", "说明"], ["Repository", "⭐ Stars", "Description"], [":---", ":---:", "---"]),
    "ai": (["项目", "⭐ Stars", "类型", "说明"], ["Project", "⭐ Stars", "Type", "Description"], [":---", ":---:", ":---", "---"]),
    "site": (["站点", "许可", "说明"], ["Site", "License", "Description"], [":---", ":---", "---"]),
    "font2": (["站点", "说明"], ["Site", "Description"], [":---", "---"]),
    "pack": (["素材包", "类别", "说明"], ["Pack", "Category", "Description"], [":---", ":---", "---"]),
    "tool": (["工具", "类型", "说明"], ["Tool", "Type", "Description"], [":---", ":---", "---"]),
}


def esc(text):
    return text.replace("|", "\\|").strip()


def stars_badge(url):
    parts = url.rstrip("/").split("/")
    if len(parts) >= 5 and parts[2] == "github.com":
        repo = f"{parts[3]}/{parts[4]}"
        return f"![stars](https://img.shields.io/github/stars/{repo}?style=flat&logo=github)"
    return ""


def pick(res, field, lang):
    """Return localized text, falling back to zh when a language is missing."""
    value = res.get(f"{field}_{lang}")
    if isinstance(value, str) and value.strip():
        return value
    if field == "name":
        return res.get("name", "") or ""
    return res.get(f"{field}_zh", "") or ""


def pick_dict(value, lang):
    if not isinstance(value, dict):
        return ""
    return value.get(lang) or value.get("zh") or ""


def row_cells(res, columns, lang):
    name = pick(res, "name", lang)
    desc = pick(res, "desc", lang).strip()
    if res.get("featured"):
        desc = "⭐ " + desc
    cells = [f"[{esc(name)}]({res['url']})"]
    if columns in ("repo", "ai"):
        cells.append(stars_badge(res["url"]))
    if columns in ("site", "font"):
        cells.append(esc(pick_dict(res.get("license_label"), lang)))
    if columns in ("ai", "pack", "tool"):
        cells.append(esc(pick_dict(res.get("type"), lang)))
    cells.append(esc(desc))
    return "| " + " | ".join(cells) + " |"


def render_readme_section(data, lang):
    by_cat = {}
    for res in data["resources"]:
        by_cat.setdefault(res["category"], []).append(res)

    out = []
    seen_parents = set()
    for idx, cat in enumerate(data["categories"]):
        cfg = RENDER[cat["id"]]
        parent = cfg["parent"]
        if parent and parent not in seen_parents:
            seen_parents.add(parent)
            p = PARENTS[parent]
            out.append(f"## {p['emoji']} {p['title_zh' if lang == 'zh' else 'title_en']}")
            out.append("")
            intro = p[f"intro_{lang}"]
            if intro:
                out.append(intro)
                out.append("")
        title = cat[f"title_{lang}"]
        prefix = "#" * cfg["level"]
        heading = f"{prefix} {cfg['emoji']} {title}" if cfg["emoji"] else f"{prefix} {title}"
        out.append(heading)
        out.append("")
        intro = cat.get(f"intro_{lang}")
        if intro:
            out.append(intro)
            out.append("")

        columns = cat["columns"]
        zh_h, en_h, align = HEADERS[columns]
        headers = zh_h if lang == "zh" else en_h
        out.append("| " + " | ".join(headers) + " |")
        out.append("| " + " | ".join(align) + " |")
        for res in by_cat.get(cat["id"], []):
            out.append(row_cells(res, columns, lang))
        out.append("")

        note = NOTES.get(cat["id"], {}).get(lang)
        if note:
            out.append(f"> {note}")
            out.append("")
        if cfg["level"] == 2 and idx < len(data["categories"]) - 1:
            out.append("---")
            out.append("")

    return "\n".join(out).rstrip() + "\n"


def render_curated(data, lang):
    by_id = {r["id"]: r for r in data["resources"]}
    headers = ["素材", "类别", "说明"] if lang == "zh" else ["Resource", "Category", "Description"]
    rows = ["| " + " | ".join(headers) + " |", "| :--- | :--- | --- |"]
    for rid in data.get("curated_cc0", []):
        res = by_id.get(rid)
        if not res:
            raise ValueError(f"curated_cc0 contains unknown id: {rid}")
        if res.get("license") != "CC0":
            raise ValueError(f"curated_cc0 entry is not CC0: {rid}")
        name = pick(res, "name", lang)
        desc = pick(res, "desc", lang).strip()
        if res.get("featured"):
            desc = "⭐ " + desc
        cat = SHORT_CAT.get(res["category"], (res["category"], res["category"]))
        rows.append(f"| [{esc(name)}]({res['url']}) | {esc(cat[0] if lang == 'zh' else cat[1])} | {esc(desc)} |")
    return "\n".join(rows)


def replace_block(text, begin, end, content):
    if begin in text and end in text:
        start = text.index(begin)
        stop = text.index(end) + len(end)
        return text[:start] + f"{begin}\n{content}\n{end}" + text[stop:]
    return text


def build_readme(path, data, lang):
    original = path.read_text(encoding="utf-8")
    section = render_readme_section(data, lang).rstrip()
    curated = render_curated(data, lang)
    updated = replace_block(original, CURATED_BEGIN, CURATED_END, curated)
    if BEGIN in updated and END in updated:
        return replace_block(updated, BEGIN, END, section)
    marker = "## 📜 许可协议说明" if lang == "zh" else "## 📜 License Guide"
    idx = updated.index(marker)
    return updated[:idx] + f"{BEGIN}\n{section}\n{END}\n\n---\n\n" + updated[idx:]


HTML_TEMPLATE = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GResource — 免费游戏素材索引 / Free Game Assets Index</title>
<meta name="description" content="可筛选的免费游戏素材索引，涵盖 2D/3D/贴图/音频/UI/字体，按许可、可商用性与类别快速查找。">
<meta property="og:title" content="GResource — 免费游戏素材索引">
<meta property="og:description" content="按许可、类别与关键词筛选免费游戏开发素材">
<meta property="og:type" content="website">
<style>
:root{--bg:#ffffff;--fg:#1f2329;--muted:#646a73;--border:#e5e6eb;--card:#f7f8fa;--accent:#1a73e8;--accent-soft:#e8f0fe;--green:#1a7f37;--green-soft:#e6f4ea}
@media(prefers-color-scheme:dark){:root{--bg:#17181a;--fg:#e8eaed;--muted:#9aa0a6;--border:#303134;--card:#202124;--accent:#8ab4f8;--accent-soft:#28334a;--green:#81c995;--green-soft:#1e3a24}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
main{max-width:1080px;margin:0 auto;padding:32px 20px 64px}
h1{font-size:24px;font-weight:600;margin:0 0 8px}
.sub{color:var(--muted);margin:0 0 24px}
.stats{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:24px}
.stat{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:10px 16px}
.stat b{font-size:18px;font-weight:600;margin-right:6px}
.stat span{color:var(--muted);font-size:12px}
.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:14px}
input,select,button{font:inherit;color:var(--fg);background:var(--bg);border:1px solid var(--border);border-radius:8px;padding:8px 12px}
input[type=search]{flex:1;min-width:220px}
button{cursor:pointer}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}
.chip{border-radius:999px;padding:5px 13px;font-size:12px;border:1px solid var(--border);background:var(--card);color:var(--muted)}
.chip.active{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:12px}
.card{border:1px solid var(--border);border-radius:10px;padding:14px 16px;display:flex;flex-direction:column;gap:7px;background:var(--bg)}
.card:hover{border-color:var(--accent)}
.card a.title{font-size:15px;font-weight:600;color:var(--fg);text-decoration:none}
.card a.title:hover{color:var(--accent)}
.badges{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.badge{font-size:11px;padding:2px 8px;border-radius:6px;background:var(--card);border:1px solid var(--border);color:var(--muted)}
.badge.cc0{background:var(--green-soft);border-color:transparent;color:var(--green)}
.desc{color:var(--muted);font-size:13px;flex:1}
.desc a{color:var(--accent)}
.meta{font-size:11px;color:var(--muted)}
footer{margin-top:36px;padding-top:18px;border-top:1px solid var(--border);color:var(--muted);font-size:12px}
footer a{color:var(--accent)}
.empty{color:var(--muted);padding:32px;text-align:center;border:1px dashed var(--border);border-radius:10px}
</style>
</head>
<body>
<main>
<h1>GResource — <span id="t-title">免费游戏素材索引</span></h1>
<p class="sub" id="t-sub"></p>
<div class="stats" id="stats"></div>
<div class="controls">
<input type="search" id="q" autocomplete="off">
<select id="cat"><option value="all"></option></select>
<select id="sort"><option value="category"></option><option value="name"></option></select>
<button id="lang">EN</button>
</div>
<div class="chips" id="chips"></div>
<div class="grid" id="grid"></div>
<footer id="footer"></footer>
</main>
<script>
window.GRESOURCE_DATA = __DATA__;
</script>
<script>
(function(){
  var D = window.GRESOURCE_DATA;
  var lang = 'zh';
  var filter = 'all';
  try {
    var licenseParam = new URLSearchParams(window.location.search).get('license');
    if (licenseParam && licenseParam.toUpperCase() === 'CC0') filter = 'cc0';
  } catch (e) {}
  var I18N = {
    zh: {
      title:'免费游戏素材索引',
      sub:'按许可、类别与关键词快速查找免费游戏开发素材。使用前请确认每个素材的具体许可。',
      search:'搜索名称、描述、许可或标签…', allCats:'全部分类', defaultSort:'按分类排序', sortName:'按名称排序',
      chips:[['all','全部'],['cc0','CC0 免署名'],['commercial','可商用'],['attribution_free','无需署名'],['assets','仅素材站']],
      count:'条资源', cc0:'条 CC0', cats:'个分类',
      commercial:'可商用', noAttr:'无需署名', featured:'推荐',
      empty:'没有匹配的条目，试试放宽筛选条件。',
      footer:'索引文档采用 CC0 1.0 发布 · 素材版权归原作者所有，商用前请核对原始许可 · ',
      footerLink:'返回 GitHub 仓库', langBtn:'EN'
    },
    en: {
      title:'Free Game Assets Index',
      sub:'Find free game development assets by license, category and keyword. Always verify each asset license before use.',
      search:'Search name, description, license or tags...', allCats:'All categories', defaultSort:'Grouped by category', sortName:'Sort by name',
      chips:[['all','All'],['cc0','CC0'],['commercial','Commercial OK'],['attribution_free','No attribution'],['assets','Asset sites only']],
      count:'resources', cc0:'CC0', cats:'categories',
      commercial:'Commercial OK', noAttr:'No attribution', featured:'Featured',
      empty:'No matching entries. Try relaxing the filters.',
      footer:'Index released under CC0 1.0 · Assets belong to their creators; verify licenses before commercial use · ',
      footerLink:'Back to GitHub repo', langBtn:'中文'
    }
  };
  var $ = function(id){return document.getElementById(id)};
  function t(){return I18N[lang]}

  function text(el,s){el.textContent=s}
  function addDesc(el, s){
    var re = /\[([^\]]+)\]\((https?:\/\/[^\)]+)\)/g, last = 0, m;
    while((m = re.exec(s)) !== null){
      if(m.index > last) el.appendChild(document.createTextNode(s.slice(last, m.index)));
      var a = document.createElement('a');
      a.href = m[2]; a.target = '_blank'; a.rel = 'noopener noreferrer';
      a.textContent = m[1];
      el.appendChild(a);
      last = re.lastIndex;
    }
    if(last < s.length) el.appendChild(document.createTextNode(s.slice(last)));
  }
  function catTitle(id){
    for(var i=0;i<D.categories.length;i++) if(D.categories[i].id===id) return D.categories[i]['title_'+lang]||D.categories[i].title_zh;
    return id;
  }
  function match(res, q){
    if(!q) return true;
    q = q.toLowerCase();
    var hay = [res.name, res.name_en||'', res.name_zh||'', res.desc_zh||'', res.desc_en||'', res.license,
      res.license_label.zh||'', res.license_label.en||'', catTitle(res.category),
      res.type ? (res.type.zh||'') + ' ' + (res.type.en||'') : ''].join(' ').toLowerCase();
    return hay.indexOf(q) !== -1;
  }
  function passFilter(res){
    if(filter==='cc0') return res.license==='CC0';
    if(filter==='commercial') return res.commercial===true;
    if(filter==='attribution_free') return res.attribution===false;
    if(filter==='assets') return res.license!=='N/A';
    return true;
  }
  function render(){
    var T = t();
    text($('t-title'), T.title); text($('t-sub'), T.sub);
    $('q').placeholder = T.search; $('lang').textContent = T.langBtn;
    $('sort').options[0].text = T.defaultSort; $('sort').options[1].text = T.sortName;
    $('cat').options[0].text = T.allCats;
    var cc0 = D.resources.filter(function(r){return r.license==='CC0'}).length;
    $('stats').innerHTML = '';
    [[D.resources.length,T.count],[cc0,T.cc0],[D.categories.length,T.cats]].forEach(function(p){
      var d=document.createElement('div'); d.className='stat';
      var b=document.createElement('b'); b.textContent=p[0];
      var s=document.createElement('span'); s.textContent=p[1];
      d.appendChild(b); d.appendChild(s); $('stats').appendChild(d);
    });
    $('chips').innerHTML = '';
    T.chips.forEach(function(c){
      var b=document.createElement('button'); b.className='chip'+(filter===c[0]?' active':'');
      b.textContent=c[1]; b.onclick=function(){filter=c[0];render()};
      $('chips').appendChild(b);
    });
    var q = $('q').value.trim(), selected = $('cat').value;
    var list = D.resources.filter(function(r){
      return (selected==='all'||r.category===selected) && passFilter(r) && match(r,q);
    });
    if($('sort').value==='name') list.sort(function(a,b){
      return (a['name_'+lang]||a.name||'').localeCompare(b['name_'+lang]||b.name||'');
    });
    $('grid').innerHTML = '';
    if(!list.length){
      var e=document.createElement('div'); e.className='empty'; e.textContent=T.empty;
      $('grid').appendChild(e);
    }
    list.forEach(function(r){
      var card=document.createElement('div'); card.className='card';
      var a=document.createElement('a'); a.className='title'; a.href=r.url;
      a.target='_blank'; a.rel='noopener noreferrer';
      a.textContent=(r['name_'+lang]||r.name||r.name_zh||'')+(r.featured?' ⭐':'');
      card.appendChild(a);
      var badges=document.createElement('div'); badges.className='badges';
      if(r.license!=='N/A'){
        var lb=document.createElement('span');
        lb.className='badge'+(r.license==='CC0'?' cc0':'');
        lb.textContent=r.license_label[lang]||r.license_label.zh||r.license; badges.appendChild(lb);
      }
      var cb=document.createElement('span'); cb.className='badge'; cb.textContent=catTitle(r.category);
      badges.appendChild(cb);
      if(r.type){var tb=document.createElement('span'); tb.className='badge'; tb.textContent=r.type[lang]||r.type.zh; badges.appendChild(tb)}
      if(r.commercial===true){var ok=document.createElement('span'); ok.className='badge'; ok.textContent=T.commercial; badges.appendChild(ok)}
      if(r.attribution===false){var na=document.createElement('span'); na.className='badge'; na.textContent=T.noAttr; badges.appendChild(na)}
      card.appendChild(badges);
      var desc=document.createElement('div'); desc.className='desc';
      addDesc(desc, r['desc_'+lang]||r.desc_zh||''); card.appendChild(desc);
      $('grid').appendChild(card);
    });
    $('footer').innerHTML='';
    $('footer').appendChild(document.createTextNode(T.footer));
    var fl=document.createElement('a');
    fl.href='https://github.com/wanzaixiaoxin/gresource'; fl.textContent=T.footerLink;
    $('footer').appendChild(fl);
  }
  D.categories.forEach(function(c){
    var o=document.createElement('option'); o.value=c.id; o.textContent=c['title_'+lang]||c.title_zh; $('cat').appendChild(o);
  });
  $('q').addEventListener('input',render);
  $('cat').addEventListener('change',render);
  $('sort').addEventListener('change',render);
  $('lang').addEventListener('click',function(){
    lang = lang==='zh'?'en':'zh';
    document.documentElement.lang = lang==='zh'?'zh-CN':'en';
    var cur=$('cat').value;
    $('cat').innerHTML='';
    var all=document.createElement('option'); all.value='all'; all.textContent=t().allCats; $('cat').appendChild(all);
    D.categories.forEach(function(c){
      var o=document.createElement('option'); o.value=c.id; o.textContent=c['title_'+lang]||c.title_zh; $('cat').appendChild(o);
    });
    $('cat').value=cur;
    render();
  });
  render();
})();
</script>
</body>
</html>
"""


def build_html(data):
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return HTML_TEMPLATE.replace("__DATA__", payload)


def main():
    check = "--check" in sys.argv
    data = json.loads(DATA.read_text(encoding="utf-8"))
    outputs = {
        ROOT / "README.md": build_readme(ROOT / "README.md", data, "zh"),
        ROOT / "README.en.md": build_readme(ROOT / "README.en.md", data, "en"),
        ROOT / "docs/index.html": build_html(data),
        ROOT / "docs/assets.json": json.dumps(data, ensure_ascii=False, indent=2) + "\n",
    }
    changed = [str(p.relative_to(ROOT)) for p, content in outputs.items()
               if not p.exists() or p.read_text(encoding="utf-8") != content]
    if check:
        if changed:
            print("Out of sync:", ", ".join(changed))
            print("Run `python3 scripts/build.py` to regenerate.")
            sys.exit(1)
        print("All generated files are in sync.")
        return
    for p, content in outputs.items():
        p.write_text(content, encoding="utf-8")
    print("Generated:", ", ".join(str(p.relative_to(ROOT)) for p in outputs))


if __name__ == "__main__":
    main()
