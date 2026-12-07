# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "ddgs",
#   "curl-cffi",
#   "pillow",
#   "pillow-avif-plugin",
# ]
# ///

import argparse
import hashlib
import io
import json
import random
import time
from pathlib import Path
from urllib.parse import quote, urlparse

import pillow_avif  # noqa: F401 - registra soporte AVIF en Pillow
from curl_cffi import requests as cffi_requests
from ddgs import DDGS
from PIL import Image, ImageDraw

TMP_DIR = Path(".tmp_visuals")
CACHE_DIR = TMP_DIR / "cache"
BIB_FILE = Path("bibliography/image-sources.json")

MAX_DOWNLOAD_BYTES = 8 * 1024 * 1024  # 8 MB tope de descarga
MAX_FINAL_BYTES = 180 * 1024          # 180 KB tope final para Git

BLOCKED_DOMAINS = {
    "shutterstock.com",
    "istockphoto.com",
    "gettyimages.com",
    "alamy.com",
    "123rf.com",
    "depositphotos.com",
    "dreamstime.com",
    "vecteezy.com",
    "stock.adobe.com",
    "freepik.com",
    "canstockphoto.com",
}


def is_blocked(url: str) -> bool:
    host = urlparse(url).netloc.lower()
    return any(b in host for b in BLOCKED_DOMAINS)


def flatten_to_rgb(img: Image.Image) -> Image.Image:
    """Compone transparencias sobre fondo blanco para evitar diagramas negros ilegibles."""
    if img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info):
        rgba = img.convert("RGBA")
        bg = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        return Image.alpha_composite(bg, rgba).convert("RGB")
    return img.convert("RGB")


def download_image_bytes(url: str, referer: str = "") -> bytes | None:
    headers = {"Accept": "image/avif,image/webp,image/png,image/jpeg,*/*;q=0.8"}
    if referer:
        headers["Referer"] = referer
    try:
        resp = cffi_requests.get(
            url,
            impersonate="chrome",
            headers=headers,
            timeout=(4, 8),
            allow_redirects=True,
            stream=True,
        )
        if resp.status_code != 200:
            return None
        ctype = resp.headers.get("Content-Type", "").lower()
        if "text/html" in ctype or "application/json" in ctype:
            return None

        buf = io.BytesIO()
        total = 0
        for chunk in resp.iter_content(chunk_size=32768):
            total += len(chunk)
            if total > MAX_DOWNLOAD_BYTES:
                return None
            buf.write(chunk)
        return buf.getvalue()
    except Exception:
        return None


def search_ddgs_with_retry(query: str, tipo, layout, size, license_img, limit: int) -> list[dict]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(f"{query}|{tipo}|{layout}|{size}|{license_img}".encode()).hexdigest()[:16]
    cache_file = CACHE_DIR / f"{key}.json"
    if cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    for attempt in range(3):
        try:
            time.sleep(random.uniform(1.5, 3.5))
            results = DDGS().images(
                query=query,
                type_image=tipo,
                layout=layout,
                size=size,
                license_image=license_img,
                max_results=limit,
            )
            if results:
                cache_file.write_text(json.dumps(results, ensure_ascii=False), encoding="utf-8")
                return results
        except Exception:
            time.sleep(2 ** (attempt + 1))
    return []


def search_wikimedia_fallback(query: str, limit: int = 8) -> list[dict]:
    """Respaldo oficial y gratuito para objetos, fotos e ilustraciones libres."""
    api = (
        "https://commons.wikimedia.org/w/api.php?"
        f"action=query&generator=search&gsrnamespace=6&gsrsearch={quote(query)}"
        f"&gsrlimit={limit}&prop=imageinfo&iiprop=url|size|extmetadata&format=json"
    )
    try:
        resp = cffi_requests.get(api, impersonate="chrome", timeout=(4, 8))
        pages = resp.json().get("query", {}).get("pages", {})
        items = []
        for page in pages.values():
            info = (page.get("imageinfo") or [{}])[0]
            img_url = info.get("url", "")
            if not img_url or img_url.lower().endswith((".svg", ".pdf", ".tif", ".tiff")):
                continue
            items.append(
                {
                    "title": page.get("title", "").replace("File:", ""),
                    "image": img_url,
                    "thumbnail": img_url,
                    "url": info.get("descriptionurl", img_url),
                }
            )
        return items
    except Exception:
        return []


def cmd_search(args):
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    for old in TMP_DIR.glob("cand_*"):
        old.unlink(missing_ok=True)
    (TMP_DIR / "grid.jpg").unlink(missing_ok=True)

    raw_results = []
    if args.source in ("auto", "ddgs"):
        raw_results = search_ddgs_with_retry(
            args.query, args.tipo, args.layout, args.size, args.license, args.n * 4
        )
    if (args.source == "wikimedia") or (args.source == "auto" and len(raw_results) < args.n):
        raw_results.extend(search_wikimedia_fallback(args.query, limit=args.n * 3))

    candidates = []
    thumbs = []

    for item in raw_results:
        if len(candidates) >= args.n:
            break
        img_url = item.get("image") or ""
        page_url = item.get("url") or img_url
        if not img_url or is_blocked(img_url) or is_blocked(page_url):
            continue

        data = download_image_bytes(img_url, referer=page_url)
        used_thumb = False
        if not data and item.get("thumbnail"):
            data = download_image_bytes(item["thumbnail"])
            used_thumb = True
        if not data:
            continue

        try:
            img = Image.open(io.BytesIO(data))
            img.load()
        except Exception:
            continue

        w, h = img.size
        if w < 400 or h < 250:
            continue

        idx = len(candidates) + 1
        raw_path = TMP_DIR / f"cand_{idx}.png"
        img.convert("RGBA").save(raw_path, "PNG")

        domain = urlparse(page_url).netloc or "wikimedia"
        candidates.append(
            {
                "id": idx,
                "raw_path": str(raw_path),
                "title": item.get("title", ""),
                "source_page": page_url,
                "image_url": item["thumbnail"] if used_thumb else img_url,
                "domain": domain,
                "width": w,
                "height": h,
                "from_thumbnail": used_thumb,
            }
        )

        tile = Image.new("RGB", (480, 340), (242, 242, 242))
        preview = flatten_to_rgb(img)
        preview.thumbnail((460, 280), Image.Resampling.LANCZOS)
        tile.paste(preview, ((480 - preview.width) // 2, (290 - preview.height) // 2))

        draw = ImageDraw.Draw(tile)
        draw.rectangle([0, 295, 480, 340], fill=(20, 20, 20))
        tag = f"#{idx} | {w}x{h} | {domain[:32]}"
        draw.text((12, 310), tag, fill=(255, 255, 255))
        thumbs.append(tile)

    if not candidates:
        print(json.dumps({"error": "No se encontraron imagenes validas.", "query": args.query}))
        return

    cols = 2
    rows = (len(thumbs) + 1) // 2
    grid = Image.new("RGB", (cols * 480, rows * 340), (220, 220, 220))
    for i, tile in enumerate(thumbs):
        grid.paste(tile, ((i % cols) * 480, (i // cols) * 340))

    grid_path = TMP_DIR / "grid.jpg"
    grid.save(grid_path, "JPEG", quality=85)

    meta_path = TMP_DIR / "candidates.json"
    meta_path.write_text(json.dumps(candidates, indent=2, ensure_ascii=False), encoding="utf-8")

    print(
        json.dumps(
            {"grid": str(grid_path), "total": len(candidates), "candidates": candidates},
            indent=2,
            ensure_ascii=False,
        )
    )


def cmd_inspect(args):
    meta_path = TMP_DIR / "candidates.json"
    if not meta_path.exists():
        raise SystemExit("Ejecuta 'search' primero.")
    candidates = json.loads(meta_path.read_text(encoding="utf-8"))
    chosen = next((c for c in candidates if c["id"] == args.id), None)
    if not chosen:
        raise SystemExit(f"ID {args.id} no encontrado.")
    print(json.dumps(chosen, indent=2, ensure_ascii=False))


def cmd_pick(args):
    meta_path = TMP_DIR / "candidates.json"
    if not meta_path.exists():
        raise SystemExit("Ejecuta 'search' primero.")

    candidates = json.loads(meta_path.read_text(encoding="utf-8"))
    chosen = next((c for c in candidates if c["id"] == args.id), None)
    if not chosen:
        raise SystemExit(f"ID {args.id} no encontrado.")

    dest = Path(args.dest)
    dest.parent.mkdir(parents=True, exist_ok=True)

    img = Image.open(chosen["raw_path"])
    if not args.keep_alpha:
        img = flatten_to_rgb(img)

    if img.width > args.max_width:
        ratio = args.max_width / img.width
        img = img.resize((args.max_width, int(img.height * ratio)), Image.Resampling.LANCZOS)

    quality = 86
    final_kb = 0.0
    while quality >= 50:
        buf = io.BytesIO()
        img.save(buf, "WEBP", quality=quality, method=6)
        if buf.tell() <= MAX_FINAL_BYTES or quality == 50:
            dest.write_bytes(buf.getvalue())
            final_kb = round(buf.tell() / 1024, 1)
            break
        quality -= 8

    BIB_FILE.parent.mkdir(parents=True, exist_ok=True)
    registry = json.loads(BIB_FILE.read_text(encoding="utf-8")) if BIB_FILE.exists() else {}
    rel_key = str(dest).replace("\\", "/")
    registry[rel_key] = {
        "title": chosen["title"],
        "source_page": chosen["source_page"],
        "image_url": chosen["image_url"],
        "note": args.note,
        "kind": args.kind,
    }
    BIB_FILE.write_text(json.dumps(registry, indent=2, ensure_ascii=False), encoding="utf-8")

    for tmp_file in TMP_DIR.glob("cand_*"):
        tmp_file.unlink(missing_ok=True)
    (TMP_DIR / "grid.jpg").unlink(missing_ok=True)
    meta_path.unlink(missing_ok=True)

    print(
        json.dumps(
            {
                "saved": rel_key,
                "size_kb": final_kb,
                "quality": quality,
                "source": chosen["source_page"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Extractor visual gratuito para agentes IA")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_search = sub.add_parser("search")
    p_search.add_argument("query", help="Consulta descriptiva en ingles")
    p_search.add_argument("--tipo", choices=["photo", "clipart", "gif", "transparent", "line"], default=None)
    p_search.add_argument("--layout", choices=["Wide", "Square", "Tall"], default="Wide")
    p_search.add_argument("--size", choices=["Small", "Medium", "Large", "Wallpaper"], default="Large")
    p_search.add_argument("--license", choices=["any", "Public", "Share", "ShareCommercially", "Modify"], default=None)
    p_search.add_argument("--source", choices=["auto", "ddgs", "wikimedia"], default="auto")
    p_search.add_argument("--n", type=int, default=4)
    p_search.set_defaults(func=cmd_search)

    p_inspect = sub.add_parser("inspect")
    p_inspect.add_argument("id", type=int)
    p_inspect.set_defaults(func=cmd_inspect)

    p_pick = sub.add_parser("pick")
    p_pick.add_argument("id", type=int)
    p_pick.add_argument("--dest", required=True, help="Ruta final .webp dentro del repo")
    p_pick.add_argument("--max-width", type=int, default=1200)
    p_pick.add_argument("--keep-alpha", action="store_true", help="Conservar transparencia en iconos")
    p_pick.add_argument("--kind", choices=["diagram", "illustration", "photo", "cheatsheet", "icon"], default="diagram")
    p_pick.add_argument("--note", default="")
    p_pick.set_defaults(func=cmd_pick)

    args = parser.parse_args()
    args.func(args)
