import os, shutil, glob

# Search common locations for the APK file
search_paths = [
    r"C:\Users\12274\Downloads",
    r"C:\Users\12274\Desktop",
    r"D:\BaiduNetdiskDownload",
]

found = []
for base in search_paths:
    if not os.path.exists(base):
        continue
    for root, dirs, files in os.walk(base):
        # Skip system/hidden
        dirs[:] = [d for d in dirs if not d.startswith('$') and d.lower() not in ('system volume information', 'recycle.bin')]
        for f in files:
            if f in ('app-release', 'app-release.apk') or f.lower().endswith('.apk'):
                full = os.path.join(root, f)
                size = os.path.getsize(full) / 1024
                found.append((full, size))

print(f"Found {len(found)} APK file(s):")
for path, size in found:
    print(f"  {size:.0f} KB - {path}")

# Copy first found APK to Desktop as .apk
if found:
    src = found[0][0]
    dst = r"C:\Users\12274\Desktop\病虫害AI.apk"
    shutil.copy2(src, dst)
    print(f"\nCopied to: {dst}")
    print(f"Size: {os.path.getsize(dst)/1024:.0f} KB")
else:
    print("\nNo APK found. Need to re-extract the zip first.")