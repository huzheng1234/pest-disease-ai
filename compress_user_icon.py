"""Compress app icon to fit webintoapp.com 256KB limit."""
from pathlib import Path
import sys

try:
    from PIL import Image
except ImportError:
    print("ERROR: Pillow not installed")
    print("Run: C:\\Users\\12274\\.workbuddy\\binaries\\python\\versions\\3.13.12\\python.exe -m pip install Pillow")
    sys.exit(1)

src_path = Path(r"C:\Users\12274\Desktop\app.png")
out_dir = Path(r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\preview\pest-app")

if not src_path.exists():
    print(f"ERROR: not found: {src_path}")
    sys.exit(1)

print(f"Source: {src_path.stat().st_size/1024:.1f} KB")

img = Image.open(src_path).convert("RGBA")

# 512x512
img_512 = img.resize((512, 512), Image.LANCZOS)
out_512 = out_dir / "icon-512.png"
img_512.save(out_512, "PNG", optimize=True)
print(f"512 PNG: {out_512.stat().st_size/1024:.1f} KB")

# 192x192
img_192 = img.resize((192, 192), Image.LANCZOS)
out_192 = out_dir / "icon-192.png"
img_192.save(out_192, "PNG", optimize=True)
print(f"192 PNG: {out_192.stat().st_size/1024:.1f} KB")

# JPEG fallback
out_jpg = out_dir / "icon-app.jpg"
bg = Image.new("RGB", (512, 512), (16, 32, 24))
bg.paste(img_512, mask=img_512.split()[3])
bg.save(out_jpg, "JPEG", quality=88, optimize=True, progressive=True)
print(f"512 JPG: {out_jpg.stat().st_size/1024:.1f} KB")

print("\nDone!")
print(f"Upload to webintoapp.com: {out_512}")