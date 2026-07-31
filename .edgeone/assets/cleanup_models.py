"""Clean up old model files and force deployment to use the new one."""
import os
import shutil

pest_dir = r"C:\Users\12274\WorkBuddy\2026-07-23-18-14-48\preview\pest-app"

# Check current state
old_model = os.path.join(pest_dir, "model_old.onnx")
new_model = os.path.join(pest_dir, "model.onnx")

print(f"model.onnx: {os.path.getsize(new_model)/1024/1024:.2f} MB")
if os.path.exists(old_model):
    print(f"model_old.onnx: {os.path.getsize(old_model)/1024/1024:.2f} MB")

# Rename old model to something that won't be confused with new
if os.path.exists(old_model):
    bak_path = os.path.join(pest_dir, "model_legacy_sm.onnx")
    if os.path.exists(bak_path):
        os.remove(bak_path)
    os.rename(old_model, bak_path)
    print(f"Renamed model_old.onnx -> model_legacy_sm.onnx")

# Also check for any other *.onnx files
for f in os.listdir(pest_dir):
    if f.endswith(".onnx"):
        path = os.path.join(pest_dir, f)
        size = os.path.getsize(path) / 1024 / 1024
        print(f"  {f}: {size:.2f} MB")

# Verify model.onnx is the new one
print(f"\nFinal model.onnx: {os.path.getsize(new_model)/1024/1024:.2f} MB")
print("Ready for deployment.")
