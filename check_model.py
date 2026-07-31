"""Check model file size and verify integrity."""
import os
import hashlib

models = [
    r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\preview\pest-app\model.onnx",
    r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\scripts\models\pest_classifier_large_fp32.onnx",
]

for path in models:
    if os.path.exists(path):
        size = os.path.getsize(path)
        print(f"{path}")
        print(f"  Size: {size/1024/1024:.2f} MB")
        with open(path, 'rb') as f:
            data = f.read(1024)
        print(f"  First 16 bytes: {data[:16].hex()}")
    else:
        print(f"NOT FOUND: {path}")
    print()
