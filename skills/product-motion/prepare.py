"""Populate the self-contained editor without uploading customer files."""
import argparse
import base64
import html
import re
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo", type=Path)
    parser.add_argument("output", type=Path)
    for key, size in (("name", 30), ("line", 68), ("cta", 44)):
        parser.add_argument("--" + key, required=True, help=f"At most {size} characters")
    parser.add_argument("--shape", choices=("16:9", "9:16", "1:1"), default="16:9")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".html" or args.photo.stat().st_size > 16 * 1024**2:
        parser.error("Use an HTML output path and a photo up to 16 MB.")
    img = args.photo.read_bytes()
    if img.startswith(b"\xff\xd8\xff"):
        mime = "jpeg"
    elif img.startswith(b"\x89PNG\r\n\x1a\n"):
        mime = "png"
    elif img.startswith(b"RIFF") and img[8:12] == b"WEBP":
        mime = "webp"
    else:
        parser.error("Use a JPEG, PNG or WebP photo.")
    src = Path(__file__).with_name("editor.html").read_text(encoding="utf-8")
    data = "data:image/" + mime + ";base64," + base64.b64encode(img).decode("ascii")
    src, count = re.subn(r'pic.src="data:image/webp;base64,[^"]+"', lambda _: 'pic.src="' + data + '"', src)
    if count != 1:
        parser.error("Editor version mismatch.")
    for key, value, limit in (("product", args.name, 30), ("line", args.line, 68), ("cta", args.cta, 44)):
        if not 0 < len(value.strip()) <= limit:
            parser.error(f"{key} requires 1 to {limit} characters")
        src = re.sub('id="' + key + '" value="[^"]*"', lambda _: 'id="' + key + '" value="' + html.escape(value) + '"', src)
    src = src.replace("<option>" + args.shape + "</option>", "<option selected>" + args.shape + "</option>")
    with args.output.open("x", encoding="utf-8") as out:
        out.write(src)

if __name__ == "__main__":
    main()
