"""
PWA / 静态服务器
启动后访问 http://localhost:8080 即可使用病虫害识别 PWA App
模型在浏览器中运行，不需要后端
"""
import http.server
import socketserver
import os
from pathlib import Path

PORT = 8080
DIR = Path(__file__).parent

# 复制最新的 FP32 ONNX 模型（已内联外部数据为单个文件）
model_dir = Path(__file__).parent.parent.parent / "scripts" / "models"

# 候选模型文件（按优先级）
model_candidates = [
    # 优先使用单文件内联模型，避免 ONNX Runtime Web 加载外部 .data 文件失败
    model_dir / "pest_classifier_fp32_inlined.onnx",
    # 备选：含外部 .data 的 71 类模型
    model_dir / "pest_classifier_fp32.onnx",
]

dst_model = DIR / "model.onnx"
copied = False
for src in model_candidates:
    if src.exists():
        import shutil
        shutil.copy2(src, dst_model)
        size_mb = dst_model.stat().st_size / (1024 * 1024)
        # 如果存在配套 .data 文件也一并复制
        data_src = src.with_suffix(src.suffix + ".data")
        data_dst = dst_model.with_suffix(dst_model.suffix + ".data")
        if data_src.exists():
            shutil.copy2(data_src, data_dst)
            size_mb += data_dst.stat().st_size / (1024 * 1024)
        print(f"  模型: {src.name} ({size_mb:.1f} MB)")
        copied = True
        break

if not copied:
    print("  ⚠️ 模型文件尚未生成，等训练完成后重启服务器")

os.chdir(DIR)

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DIR), **kwargs)

    def end_headers(self):
        # 移除了 COOP/COEP 隔离头：
        # 这些头会阻止 CDN 加载 ONNX Runtime Web，导致 PWA 卡在加载页。
        # 对于 320KB 的模型，单线程 WASM 完全够用。
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

    def guess_type(self, path):
        # 确保 .wasm 返回正确的 MIME 类型
        if path.endswith('.wasm'):
            return 'application/wasm'
        return super().guess_type(path)

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"\n  农情AI PWA 已启动")
    print(f"  http://localhost:{PORT}")
    print(f"  手机扫码/浏览器打开即可使用")
    print(f"  (模型在浏览器中运行，完全离线)\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  已停止")
