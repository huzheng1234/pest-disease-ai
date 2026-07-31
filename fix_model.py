"""
Copy the trained 16.4MB MobileNetV3-Large model to PWA directory.
"""
import os
import shutil

src = r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\scripts\models\pest_classifier_large_fp32.onnx"
dst = r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\preview\pest-app\model.onnx"

print(f"Source: {src}")
print(f"  Exists: {os.path.exists(src)}")
print(f"  Size:   {os.path.getsize(src)/1024/1024:.2f} MB")

print(f"Dest:   {dst}")
print(f"  Exists: {os.path.exists(dst)}")
if os.path.exists(dst):
    print(f"  Old Size: {os.path.getsize(dst)/1024/1024:.2f} MB")

# Remove old model and copy new one
if os.path.exists(dst):
    os.remove(dst)
shutil.copy2(src, dst)

print(f"\nDone! New model.onnx: {os.path.getsize(dst)/1024/1024:.2f} MB")
print("Expected: 16.4 MB")
if os.path.getsize(dst)/1024/1024 < 15:
    print("WARNING: Model is too small, something is wrong.")
