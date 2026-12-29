# 🎮 GResource — Free Game Assets Index

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](https://creativecommons.org/publicdomain/zero/1.0/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](https://github.com/wanzaixiaoxin/gresource/pulls)
[![GitHub contributors](https://img.shields.io/github/contributors/wanzaixiaoxin/gresource)](https://github.com/wanzaixiaoxin/gresource/graphs/contributors)
[![Link Checker](https://github.com/wanzaixiaoxin/gresource/actions/workflows/link-check.yml/badge.svg)](https://github.com/wanzaixiaoxin/gresource/actions/workflows/link-check.yml)

[中文](README.md) | **English**

A curated index of **free** game development assets across the internet — images, sprites, 3D models, textures, audio, fonts, UI, and more.

🔎 [Interactive index](https://wanzaixiaoxin.github.io/gresource/) (filter by license / category / keyword) · 📄 [Structured data](data/assets.json)

> ⚠️ **License Notice**: Always verify the license of each asset before use. Prefer **CC0** (public domain — commercial use OK, no attribution required) whenever possible.

## 🧭 Quick Find

| Looking for… | Jump to |
|---|---|
| Public domain, commercial OK (CC0) | [⭐ CC0 picks](#-cc0-picks-public-domain-no-attribution) · [Filter by license](https://wanzaixiaoxin.github.io/gresource/?license=CC0) |
| 2D sprites / pixel art | [2D art](#-2d-art--sprites--pixel-art) |
| Low-poly 3D models | [3D models](#-3d-models) |
| PBR textures / materials | [Textures](#-textures--materials) |
| SFX / BGM | [Sound effects](#-sound-effects) · [Music](#-music) |
| UI / icons | [Icons / UI](#-icons--ui) |
| Let an AI agent find assets | [AI Agent / MCP Tools](#-ai-agent--mcp-tools) |

## ⭐ CC0 Picks (Public Domain, No Attribution)

<!-- BEGIN:CURATED -->
| Resource | Category | Description |
| :--- | :--- | --- |
| [Kenney.nl](https://kenney.nl/assets) | All-in-one | ⭐ 40,000+ assets (2D/3D/UI/audio) — the gold standard of free game assets |
| [Pixel Frog](https://pixelfrog-assets.itch.io/) | 2D art | High-quality pixel art packs |
| [Quaternius](https://quaternius.com/) | 3D models | ⭐ Huge library of low-poly 3D packs |
| [Mint Free 3D Models](https://mint.gg/free-3d-models) | 3D models | ⭐ 8,500+ free textured GLB 3D models, no login required; includes [AI 3D generation](https://mint.gg/free-ai-3d-model-generator) and [3D MCP](https://mint.gg/3d-mcp-server) |
| [ambientCG](https://ambientcg.com/) | Textures | ⭐ 1,500+ PBR materials with full map sets |
| [Poly Haven](https://polyhaven.com/textures) | Textures | Photorealistic PBR materials |
| [Kenney Audio](https://kenney.nl/assets?q=audio) | Audio | Game SFX / UI sounds |
| [UI Pack](https://kenney.nl/assets/ui-pack) | Kenney pack | General UI (430 files: buttons/panels/sliders) |
<!-- END:CURATED -->

## 📑 Table of Contents

- [🧭 Quick Find](#-quick-find)
- [⭐ CC0 Picks (Public Domain, No Attribution)](#-cc0-picks-public-domain-no-attribution)
- [GitHub Index Repositories](#-github-index-repositories)
- [AI Agent / MCP Tools](#-ai-agent--mcp-tools)
- [All-in-One Asset Sites](#-all-in-one-asset-sites)
- [2D Art / Sprites / Pixel Art](#-2d-art--sprites--pixel-art)
- [3D Models](#-3d-models)
- [Textures / Materials](#-textures--materials)
- [Audio (SFX / Music)](#-audio-sfx--music)
- [Icons / UI](#-icons--ui)
- [Fonts](#-fonts)
- [Asset Creation Tools](#-asset-creation-tools)
- [License Guide](#-license-guide)

---

<!-- BEGIN:GENERATED -->
## 📚 GitHub Index Repositories

Other great curated lists:

| Repository | ⭐ Stars | Description |
| :--- | :---: | --- |
| [Calinou/awesome-gamedev](https://github.com/Calinou/awesome-gamedev) | ![stars](https://img.shields.io/github/stars/Calinou/awesome-gamedev?style=flat&logo=github) | Classic awesome list of free/libre game development resources |
| [skywind3000/awesome-gamedev](https://github.com/skywind3000/awesome-gamedev) | ![stars](https://img.shields.io/github/stars/skywind3000/awesome-gamedev?style=flat&logo=github) | Gamedev resources: assets, tools, engines, tutorials |
| [madjin/awesome-cc0](https://github.com/madjin/awesome-cc0) | ![stars](https://img.shields.io/github/stars/madjin/awesome-cc0?style=flat&logo=github) | Dedicated to CC0 (public domain) assets |
| [HotpotDesign/Game-Assets-And-Resources](https://github.com/HotpotDesign/Game-Assets-And-Resources) | ![stars](https://img.shields.io/github/stars/HotpotDesign/Game-Assets-And-Resources?style=flat&logo=github) | 150+ asset sites (free + paid) |
| [teamgravitydev/gamedev-free-resources](https://github.com/teamgravitydev/gamedev-free-resources) | ![stars](https://img.shields.io/github/stars/teamgravitydev/gamedev-free-resources?style=flat&logo=github) | Completely free 2D/3D/audio assets |
| [ahnerd/creative-commons-game-assets-collection](https://github.com/ahnerd/creative-commons-game-assets-collection) | ![stars](https://img.shields.io/github/stars/ahnerd/creative-commons-game-assets-collection?style=flat&logo=github) | Creative Commons asset site collection |
| [butStill/UnityResourceMegaList](https://github.com/butStill/UnityResourceMegaList) | ![stars](https://img.shields.io/github/stars/butStill/UnityResourceMegaList?style=flat&logo=github) | Unity-focused free resource mega list |

---

## 🤖 AI Agent / MCP Tools

Projects that let AI agents (Claude Code / Cursor / Codex, etc.) search or generate game assets:

### Search / Index

| Project | ⭐ Stars | Type | Description |
| :--- | :---: | :--- | --- |
| [sudoriaa/game-asset-finder-mcp](https://github.com/sudoriaa/game-asset-finder-mcp) | ![stars](https://img.shields.io/github/stars/sudoriaa/game-asset-finder-mcp?style=flat&logo=github) | MCP | ⭐ Search-first MCP aggregating multiple public asset sources + local libraries, with keyword expansion and license labeling |
| [zhsj0089944/roblox-free-assets.skill](https://github.com/zhsj0089944/roblox-free-assets.skill) | ![stars](https://img.shields.io/github/stars/zhsj0089944/roblox-free-assets.skill?style=flat&logo=github) | Skill | Local index of 4,176+ free commercial-use icons; search → download → convert pipeline |

### AI Generation

| Project | ⭐ Stars | Type | Description |
| :--- | :---: | :--- | --- |
| [lightblink/cocos-asset-forge-mcp](https://github.com/lightblink/cocos-asset-forge-mcp) | ![stars](https://img.shields.io/github/stars/lightblink/cocos-asset-forge-mcp?style=flat&logo=github) | MCP | For Cocos Creator: generate sprites, sprite sheets, tilesets, UI, SFX with auto engine-ready processing |
| [Flux159/mcp-game-asset-gen](https://github.com/Flux159/mcp-game-asset-gen) | ![stars](https://img.shields.io/github/stars/Flux159/mcp-game-asset-gen?style=flat&logo=github) | MCP | Character sheets, pixel art (transparent bg), textures, image-to-3D (GLB) |
| [Ludo-AI/ludo-mcp](https://github.com/Ludo-AI/ludo-mcp) | ![stars](https://img.shields.io/github/stars/Ludo-AI/ludo-mcp?style=flat&logo=github) | MCP | Commercial API: sprites, 3D models, rigging/animation, SFX, music, voice (API key required) |
| [ybuild-ai/ai-game-art-pipeline-skill](https://github.com/ybuild-ai/ai-game-art-pipeline-skill) | ![stars](https://img.shields.io/github/stars/ybuild-ai/ai-game-art-pipeline-skill?style=flat&logo=github) | Skill | Teaches agents to turn AI images/videos into runtime-ready assets (background removal, frame extraction, QA) |
| [chongdashu/ai-game-spritesheets](https://github.com/chongdashu/ai-game-spritesheets) | ![stars](https://img.shields.io/github/stars/chongdashu/ai-game-spritesheets?style=flat&logo=github) | Pipeline | Prompt pipeline for consistent character spritesheets/walk cycles with GPT Image + Seedance |

> ⚠️ Copyright of AI-generated assets varies by platform — check the provider's terms before commercial use.

## 🎯 All-in-One Asset Sites

Multi-category assets in one place:

| Site | License | Description |
| :--- | :--- | --- |
| [Kenney.nl](https://kenney.nl/assets) | CC0 | ⭐ 40,000+ assets (2D/3D/UI/audio) — the gold standard of free game assets |
| [OpenGameArt.org](https://opengameart.org/) | Mixed | Community-driven; filter by CC0/CC-BY/GPL |
| [itch.io Assets](https://itch.io/game-assets) | Mixed | Tons of free/paid asset packs, frequent limited-time freebies |
| [CraftPix](https://craftpix.net/freebies/) | Freebies OK for commercial | High-quality 2D assets, regularly updated free section |
| [GameArt2D](https://www.gameart2d.com/freebies.html) | CC0 | 2D game art freebies |

---

### ⭐ Curated Kenney Packs (all CC0)

| Pack | Category | Description |
| :--- | :--- | --- |
| [Space Shooter Redux](https://kenney.nl/assets/space-shooter-redux) | 2D | Space shooter assets (295 files: ships/lasers/VFX) |
| [UI Pack](https://kenney.nl/assets/ui-pack) | 2D/UI | General UI (430 files: buttons/panels/sliders) |
| [UI Pack - Sci-Fi](https://kenney.nl/assets/ui-pack-sci-fi) | 2D/UI | Sci-fi style UI |
| [Game Icons](https://kenney.nl/assets/game-icons) | 2D/Icons | General game icons |
| [Input Prompts](https://kenney.nl/assets/input-prompts) | 2D/UI | Controller/keyboard button prompts (Xbox/PS/Switch/Steam Deck, etc.) |
| [Fantasy UI Borders](https://kenney.nl/assets/fantasy-ui-borders) | 2D/UI | Fantasy UI borders |
| [Impact Sounds](https://kenney.nl/assets/impact-sounds) | Audio | Hit/impact SFX (130 files) |
| [Interface Sounds](https://kenney.nl/assets/interface-sounds) | Audio | UI interaction SFX |
| [RPG Audio](https://kenney.nl/assets/rpg-audio) | Audio | RPG sound pack |
| [Casino Audio](https://kenney.nl/assets/casino-audio) | Audio | Card/casino SFX |
| [Sci-fi Sounds](https://kenney.nl/assets/sci-fi-sounds) | Audio | Sci-fi SFX |
| [Kenney Fonts](https://kenney.nl/assets/kenney-fonts) | Fonts | Game-style font collection |

> 📦 Grab the [All-in-1 bundle (itch.io)](https://kenney.itch.io/kenney-game-assets-1), or browse all 40k+ assets at the [Kenney assets overview](https://kenney.nl/assets).

## 🖼️ 2D Art / Sprites / Pixel Art

| Site | License | Description |
| :--- | :--- | --- |
| [Kenney.nl](https://kenney.nl/assets) | CC0 | Sprites, tilesets, UI kits |
| [OpenGameArt](https://opengameart.org/) | Mixed | Pixel art, spritesheets, character animations |
| [Pixel Frog](https://pixelfrog-assets.itch.io/) | CC0 | High-quality pixel art packs |
| [0x72](https://0x72.itch.io/) | CC0 | Pixel-style characters/environments |
| [SpriteLib](https://widgetworx.com/spritelib/) | Free | Classic free sprite library |
| [LPC Spritesheet Generator](https://sanderfrenken.github.io/Universal-LPC-Spritesheet-Character-Generator/) | CC-BY-SA / GPL | Universal 2D character generator |
| [Pixabay](https://pixabay.com/) | Pixabay license | Free illustrations & vectors, no attribution |
| [StickPNG](https://www.stickpng.com/) | Mixed | Transparent-background PNGs |

---

## 🧊 3D Models

| Site | License | Description |
| :--- | :--- | --- |
| [Quaternius](https://quaternius.com/) | CC0 | ⭐ Huge library of low-poly 3D packs |
| [KayKit](https://kaylousberg.itch.io/) | CC0 | Polished low-poly character/environment kits |
| [Horrd](https://horrd.com/packs/) | CC0 | Plant, chair and cookware packs with 20 GLB models each. Compare triangle counts and file sizes before downloading. |
| [Kenney.nl](https://kenney.nl/assets) | CC0 | 2D + 3D assets |
| [Poly Haven](https://polyhaven.com/) | CC0 | Professional-grade models / textures / HDRIs |
| [Mint Free 3D Models](https://mint.gg/free-3d-models) | CC0 | ⭐ 8,500+ free textured GLB 3D models, no login required; includes [AI 3D generation](https://mint.gg/free-ai-3d-model-generator) and [3D MCP](https://mint.gg/3d-mcp-server) |
| [Sketchfab (CC filter)](https://sketchfab.com/search?licenses=322ec74963fa419b29cbee4cc6e15dc&type=models) | Mixed | Filterable by CC0/CC-BY |
| [Mixamo](https://www.mixamo.com/) | Free for commercial | ⭐ Adobe character models + auto-rigging & animation |
| [BlendSwap](https://www.blendswap.com/) | Mixed | Blender model community, CC0 filterable |
| [The Base Mesh](https://thebasemesh.com/) | CC0 | 900+ base meshes |
| [Free3D](https://free3d.com/) | Mixed | Free 3D model collection |
| [NASA 3D](https://nasa3d.arc.nasa.gov/) | Public domain | Official NASA space models |

---

## 🧱 Textures / Materials

| Site | License | Description |
| :--- | :--- | --- |
| [ambientCG](https://ambientcg.com/) | CC0 | ⭐ 1,500+ PBR materials with full map sets |
| [Poly Haven](https://polyhaven.com/textures) | CC0 | Photorealistic PBR materials |
| [3DTextures.me](https://3dtextures.me/) | CC0 | 1,000+ seamless PBR materials |
| [Texture Ninja](https://texture.ninja/) | CC0 | 5,000+ textures |
| [Share Textures](https://www.sharetextures.com/) | CC0 | PBR material library |
| [Textures.com](https://www.textures.com/) | Free quota | Daily free download credits |
| [OpenGameArt - Textures](https://opengameart.org/) | Mixed | Game-oriented textures |

---

## 🔊 Audio (SFX / Music)

### Sound Effects

| Site | License | Description |
| :--- | :--- | --- |
| [Freesound](https://freesound.org/) | Mixed | ⭐ Largest SFX community — filter for CC0 |
| [Kenney Audio](https://kenney.nl/assets?q=audio) | CC0 | Game SFX / UI sounds |
| [Zapsplat](https://www.zapsplat.com/) | Free w/ attribution | 100,000+ SFX & music |
| [GameSounds.xyz](https://gamesounds.xyz/) | Free | SFX curated for games |
| [SoundBible](https://soundbible.com/) | Mixed | Royalty-free SFX archive |
| [Pixabay SFX](https://pixabay.com/sound-effects/) | Pixabay license | Free SFX, no attribution |

### Music

| Site | License | Description |
| :--- | :--- | --- |
| [Incompetech (Kevin MacLeod)](https://incompetech.com/) | CC-BY | ⭐ Massive royalty-free BGM catalog by genre/mood |
| [Free Music Archive](https://freemusicarchive.org/) | Mixed | Public domain / CC music |
| [Musopen](https://musopen.org/music/) | Public domain | Classical music |
| [OpenGameArt - Music](https://opengameart.org/) | Mixed | Game-oriented BGM |
| [Bensound](https://www.bensound.com/) | Free w/ attribution | Background music |
| [Silverman Sound](https://www.silvermansound.com/free-music) | CC-BY | Free game music |

## 🎯 Icons / UI

| Site | License | Description |
| :--- | :--- | --- |
| [Game-Icons.net](https://game-icons.net/) | CC-BY 3.0 | ⭐ 4,000+ game-specific icons (SVG) |
| [Kenney UI Kits](https://kenney.nl/assets?q=ui) | CC0 | Complete game UI packs |
| [World Pixel UI free samples](https://github.com/DLAte-1201/free-pixel-ui-godot-rpgmaker) | Custom | Pixel UI samples for Godot 4 / RPG Maker and 100 icons; commercial use OK, no asset resale; AI assisted (script-drawn) |
| [Ionicons](https://ionicons.com/) | MIT | General-purpose icon set |
| [SVG Repo](https://www.svgrepo.com/) | Mixed | 500k+ SVG icons, CC0 filterable |

---

## 🔤 Fonts

| Site | Description |
| :--- | --- |
| [Google Fonts](https://fonts.google.com/) | Open-source fonts, commercial OK |
| [Font Squirrel](https://www.fontsquirrel.com/) | Filtered free-for-commercial fonts |
| [DaFont](https://www.dafont.com/) | Check personal vs. commercial license per font |
| [Font Library](https://fontlibrary.org/) | Libre fonts |

---

## 🛠️ Asset Creation Tools

| Tool | Type | Description |
| :--- | :--- | --- |
| [Blender](https://www.blender.org/) | 3D | ⭐ Free & open-source 3D modeling/animation |
| [Aseprite](https://www.aseprite.org/) | Pixel art | Industry standard ($20, or free if self-compiled) |
| [Piskel](https://www.piskelapp.com/) | Pixel art | Free online pixel art editor |
| [GIMP](https://www.gimp.org/) | Image | Free & open-source image editor |
| [Krita](https://krita.org/) | Painting | Free & open-source digital painting |
| [Bfxr](https://www.bfxr.net/) | SFX | Classic 8-bit SFX generator |
| [ChipTone](https://sfbgames.itch.io/chiptone) | SFX | Online SFX generator |
| [LMMS](https://lmms.io/) | Music | Free & open-source music production |
| [Audacity](https://www.audacityteam.org/) | Audio | Free & open-source audio editor |
| [Tiled](https://www.mapeditor.org/) | Maps | 2D tilemap editor |
| [Lospec](https://lospec.com/) | Palettes | Pixel art palettes & tutorials |
<!-- END:GENERATED -->

---

## 📜 License Guide

| License | Commercial | Attribution | Notes |
|---------|:----------:|:-----------:|-------|
| **CC0** (Public Domain) | ✅ | Not required | ✅ Safest — use anywhere |
| **CC-BY** | ✅ | Required | A credits line is enough |
| **CC-BY-SA** | ✅ | Required | Derivatives must be shared under the same license |
| **CC-BY-NC** | ❌ | Required | Non-commercial projects only |
| **GPL** | ⚠️ | — | May require open-sourcing your game; read carefully |
| **MIT** | ✅ | Required | Permissive open-source license, common for code |

> 💡 **Tip**: Prefer CC0 assets (Kenney, Quaternius, KayKit, Poly Haven, ambientCG) — safe for any project with zero attribution worries.

---

## 🤝 Contributing

Issues and PRs are welcome — suggest more high-quality free asset resources!

### How to add a resource

1. Append an entry to `resources` in [`data/assets.json`](data/assets.json) with `url`, `license`, `commercial`, `attribution`, and `desc_zh`; **one language is enough** — `desc_en` can be left empty and translated later by the community;
2. Open a PR — CI validates the schema and added links, and regenerates both READMEs and the interactive index automatically after merge; no manual sync needed;
3. Optionally run `python3 scripts/build.py` locally to preview the generated output.

### Contributors

Thanks to these people for contributing to this project:

[![Contributors](https://contrib.rocks/image?repo=wanzaixiaoxin/gresource&max=100)](https://github.com/wanzaixiaoxin/gresource/graphs/contributors)

## License

This index document is released under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
