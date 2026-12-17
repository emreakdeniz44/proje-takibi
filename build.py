"""index.html'i üretir: src/app.html içine SheetJS kütüphanesini gömer."""
from pathlib import Path

root = Path(__file__).parent
src = (root / "src" / "app.html").read_text(encoding="utf-8")
lib = (root / "vendor" / "xlsx.full.min.js").read_text(encoding="utf-8")
assert "/*__XLSX__*/" in src
(root / "index.html").write_text(src.replace("/*__XLSX__*/", lib, 1), encoding="utf-8")
print("index.html yazıldı")
