# Stage 11 preflight｜下载、生成和核验所选封面（执行交接）

**目前真正已上 GitHub：**双语正文、双语SEO/GEO、来源/版权证明、选图决策、素材映射和此执行脚本。**图片原始二进制文件尚未进入GitHub**；不能把文件链接冒充现成封面或写`VISUAL_QA_PASS`。

## 已锁定素材

- Commons source: https://commons.wikimedia.org/wiki/File:Historical_peninsula_and_modern_skyline_of_Istanbul.jpg
- Artist: Hunanuk.
- Licence: **CC0 1.0** https://creativecommons.org/publicdomain/zero/1.0/
- Original file: 3301 × 1595 JPEG. No external account/license fee is required for copyright reuse. Do not replace with a photo search thumbnail, Getty, Unsplash, or any other random picture.
- It is **illustrative of Istanbul geography only**; not FSB offices, regulatory supervision, stablecoins actually being paid, or YiPex's Turkish services.

## One execution step for the implementation Agent

From a local checkout with both `my-ai-context` and `yipex-website` accessible:

```bash
python3 -m pip show Pillow  # If absent: install Pillow into an isolated environment
python3 my-ai-context/projects/yipex/articles/2026-11-16-fsb-turkiye-stablecoin-regulation/17_stage_new_cover.py \
  --website-root yipex-website
```

The script intentionally:
1. Downloads the **exact approved original** from Commons with redirect support (not an image search preview).
2. Checks 3301×1595 source dimensions.
3. Scans existing `yipex-website/public/assets/` raster images for exact SHA256 and near-duplicate dHash. **Fails closed if duplicates are detected**.
4. Writes fresh hero (1600×840 WebP), card (800×450 WebP) and OG (1200×630 JPEG) files to `yipex-website/public/assets/fsb-turkiye-stablecoin-regulation-2026/`, plus a local `source-provenance.json` with computed hashes.
5. Does **not** commit/push/deploy itself and does not treat generated files as visually approved.

The script uses **Python 3 and Pillow only** for offline image processing; it does not add Pillow to the YiPex website or factory runtime. If network requests are blocked, stop with a real failure; **do not use unapproved substitutes**.

## Required human/AI visual QA after staging

- Open all three image outputs. Confirm skyline and skyline buildings remain, with no extreme crop, distortion, watermarks, political/institutional implied endorsement or strange face/brand element.
- Check hero/card in real site template at 360/375/390/414px and desktop; check 1200×630 OG preview. WebP file can be static hero; OG is JPG for compatibility.
- Validate file hashes and rights manifest; update [14_Source_License_Manifest.md](./14_Source_License_Manifest.md) or implementation handoff with actual source SHA256, derivative SHA256 and observed dimensions.
- Verify the newly staged visual is absent from existing published images (the script provides SHA/dHash evidence; inspect any close visual match manually).
- Only after visual and duplication QA passes, commit three binary assets + provenance into `yipex-website` along with article implementation and request separate browser QA. No public hotlinks.

## Publish boundary

**Current status**: `RIGHTS_VERIFIED / SOURCE_SELECTED / BINARY_PENDING / VISUAL_QA_NOT_RUN / NOT_DEPLOYED`. Github package files are ready for an implementation agent. They are **not** equivalent to completed browser or release QA.
