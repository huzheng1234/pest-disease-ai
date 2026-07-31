"""Delete old version files - keep only new model.onnx and app files."""
import os

base = r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\preview\pest-app"

old_files = [
    "model_old.onnx",       # old MobileNetV3-Small
    "imagenet_classes.json", # old ImageNet 1000 classes
    "compress_icon.py",     # dev helper
    "compress_user_icon.py", # dev helper
    "extract_zip.py",       # dev helper
    "find_apk.py",          # dev helper
    "server.py",            # dev server
]

for f in old_files:
    path = os.path.join(base, f)
    if os.path.exists(path):
        os.remove(path)
        print(f"Deleted: {f}")
    else:
        print(f"Skipped (not found): {f}")

print("\nCleanup done! Remaining files:")
for f in sorted(os.listdir(base)):
    if os.path.isfile(os.path.join(base, f)):
        size = os.path.getsize(os.path.join(base, f)) / 1024
        print(f"  {f} ({size:.1f} KB)")
    # Also check folders
    elif os.path.isdir(os.path.join(base, f)):
        print(f"  [{f}] (folder)")