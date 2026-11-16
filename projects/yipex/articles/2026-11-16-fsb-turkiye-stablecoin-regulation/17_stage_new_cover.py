#!/usr/bin/env python3
"""Stage the exact CC0 FSB Türkiye cover from Wikimedia Commons.

Do not run in CI automatically. Does not commit or deploy.
Requires Python 3 and Pillow, only for offline image preparation.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
from pathlib import Path
import sys
from urllib.request import Request, urlopen
from PIL import Image, ImageOps

SOURCE_PAGE = "https://commons.wikimedia.org/wiki/File:Historical_peninsula_and_modern_skyline_of_Istanbul.jpg"
ORIGINAL_URL = "https://commons.wikimedia.org/wiki/Special:Redirect/file/Historical_peninsula_and_modern_skyline_of_Istanbul.jpg"
LICENSE_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
SLUG = "fsb-turkiye-stablecoin-regulation-2026"
EXPECTED_SIZE = (3301, 1595)
REUSE_DISTANCE = 6
RASTER = {".jpg", ".jpeg", ".png", ".webp", ".avif", ".bmp", ".tif", ".tiff"}

def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()

def dhash(im: Image.Image) -> int:
    small = ImageOps.exif_transpose(im).convert("L").resize((9, 8))
    vals = list(small.getdata())
    bits = 0
    for y in range(8):
        for x in range(8):
            bits = (bits << 1) | int(vals[y * 9 + x] > vals[y * 9 + x + 1])
    return bits

def check_duplicate(source: Image.Image, raw_digest: str, asset_root: Path, destination: Path) -> None:
    sig = dhash(source)
    hits = []
    if asset_root.exists():
        for path in asset_root.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in RASTER or destination in path.parents:
                continue
            try:
                b = path.read_bytes()
                if sha256(b) == raw_digest:
                    hits.append((str(path), "exact SHA256"))
                    continue
                with Image.open(io.BytesIO(b)) as other:
                    distance = (dhash(other) ^ sig).bit_count()
                    if distance <= REUSE_DISTANCE:
                        hits.append((str(path), f"near-duplicate dHash distance={distance}"))
            except (OSError, ValueError):
                continue
    if hits:
        for path, reason in hits:
            print(f"BLOCKED: previously used/visually similar: {path} ({reason})", file=sys.stderr)
        raise SystemExit("Photo reuse check failed. Obtain fresh approval before changing the source.")

def save(output: Path, image: Image.Image, fmt: str, **kwargs) -> dict:
    image.save(output, fmt, **kwargs)
    with Image.open(output) as verify:
        size = verify.size
    return {"file": output.name, "sha256": sha256(output.read_bytes()), "size": list(size), "bytes": output.stat().st_size, "format": fmt}

def main() -> None:
    cli = argparse.ArgumentParser()
    cli.add_argument("--website-root", required=True, help="Path to checked-out yipex-website repository")
    args = cli.parse_args()

    root = Path(args.website_root).expanduser().resolve()
    asset_root = root / "public" / "assets"
    if not (root / "src" / "pages.mjs").exists() or not asset_root.exists():
        raise SystemExit(f"Not a verified yipex-website checkout: {root}")
    destination = asset_root / SLUG
    request = Request(ORIGINAL_URL, headers={"User-Agent": "YiPexEditorialAssetStager/1.0 (+https://yipex.tech/)", "Accept": "image/jpeg,image/*;q=0.8"})
    with urlopen(request, timeout=45) as response:
        raw = response.read(12 * 1024 * 1024 + 1)
        mime = response.headers.get("Content-Type", "")
        final_url = response.url
    if len(raw) > 12 * 1024 * 1024:
        raise SystemExit("Source unexpectedly exceeds 12MB; abort.")
    if not raw.startswith(b"\xff\xd8") or "image" not in mime:
        raise SystemExit(f"Unexpected source response; content_type={mime}, url={final_url}")
    raw_digest = sha256(raw)
    with Image.open(io.BytesIO(raw)) as input_image:
        input_image.load()
        im = ImageOps.exif_transpose(input_image).convert("RGB")
    if im.size != EXPECTED_SIZE:
        raise SystemExit(f"Source version changed: dimensions {im.size}, expected {EXPECTED_SIZE}")
    check_duplicate(im, raw_digest, asset_root, destination)
    destination.mkdir(parents=True, exist_ok=True)
    provenance_dir = root / "docs" / "editorial" / SLUG
    provenance_dir.mkdir(parents=True, exist_ok=True)
    originals = provenance_dir / "original-commons.jpg"
    originals.write_bytes(raw)

    outputs = [
        save(destination / "istanbul-skyline-hero.webp", ImageOps.fit(im, (1600, 840), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5)), "WEBP", quality=83, method=6),
        save(destination / "istanbul-skyline-card.webp", ImageOps.fit(im, (800, 450), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5)), "WEBP", quality=82, method=6),
        save(destination / "istanbul-skyline-og.jpg", ImageOps.fit(im, (1200, 630), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5)), "JPEG", quality=84, optimize=True, progressive=True),
    ]
    report = {
        "status": "BINARY_STAGED_VISUAL_QA_PENDING_NOT_DEPLOYED",
        "source_page": SOURCE_PAGE, "download_url": ORIGINAL_URL, "redirected_url": final_url,
        "author": "Hunanuk", "license": "CC0 1.0", "license_url": LICENSE_URL,
        "source_size": list(im.size), "source_sha256": raw_digest, "source_bytes": len(raw),
        "duplicate_scan": "No exact source SHA256 or dHash<=6 match among preexisting public/assets raster images",
        "derivatives": outputs, "user_facing_credit_optional": "Hunanuk / Wikimedia Commons (CC0)",
        "rights_notes": "The photo depicts Istanbul, not the FSB, CMB, TCMB or YiPex premises.",
        "required_next_gate": "Visual QA and bilingual browser/mobile QA; manual commit only after review"
    }
    (provenance_dir / "source-provenance.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    print("STAGED, NOT APPROVED: inspect all crops before committing/publishing.")

if __name__ == "__main__":
    main()
