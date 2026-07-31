"""压缩 PWA 图标到 256KB 以内"""
import os
import sys
from pathlib import Path

# 尝试导入 PIL
try:
    from PIL import Image
except ImportError:
    print("需要安装 Pillow：")
    print("pip install Pillow")
    sys.exit(1)

base = Path(r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\preview\pest-app")

for name in ["icon-192.png", "icon-512.png"]:
    src = base / name
    if not src.exists():
        print(f"跳过：{src} 不存在")
        continue

    print(f"\n处理：{name} ({src.stat().st_size/1024:.1f} KB)")
    img = Image.open(src).convert("RGBA")

    # 缩小到 256x256 (webintoapp 限制)，保留 192 也行但建议 512 转 256 更小
    target_size = 256 if "512" in name else 192
    img = img.resize((target_size, target_size), Image.LANCZOS)

    # 保存为压缩 PNG
    out = src  # 原地覆盖
    img.save(out, "PNG", optimize=True)

    # 如果还太大，尝试 JPEG
    new_size = out.stat().st_size / 1024
    print(f"  压缩后：{new_size:.1f} KB")
    if new_size > 256:
        print("  PNG 还太大，转 JPEG...")
        # 转成 jpg（去透明通道）
        bg = Image.new("RGB", (target_size, target_size), (255, 255, 255))
        bg.paste(img, mask=img.split()[3] if img.mode == "RGBA" else None)
        bg.save(out.with_suffix(".jpg"), "JPEG", quality=85, optimize=True)
        print(f"  JPEG 大小：{out.with_suffix('.jpg').stat().st_size/1024:.1f} KB")

print("\n完成！现在重新上传到 webintoapp.com 试试。")