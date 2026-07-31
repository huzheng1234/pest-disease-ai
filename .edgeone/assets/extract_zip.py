import zipfile, os

src = r"C:\Users\12274\Downloads\轻量化AI病虫害检测模型 1.0.zip"
dst = r"C:\Users\12274\Downloads\pest-app-apk"

os.makedirs(dst, exist_ok=True)

with zipfile.ZipFile(src, 'r') as z:
    for name in z.namelist():
        print(name)
    z.extractall(dst)

print(f"\nDone! APK extracted to: {dst}")