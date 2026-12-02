import os

# Pemenang turnamen internal (99 karakter, gate 1-140, Bahasa Indonesia):
# kontras harga konkret — Rp3 ribu di warung vs Rp30 ribu di hotel —
# ditutup sindiran "label dan gengsi": isinya sama, yang dijual
# sebenarnya adalah gengsinya.
TEXT = "Semua air sama? Air mineral Rp3 ribu di warung, Rp30 ribu di hotel\u2014yang beda cuma label dan gengsi."

# Penulisan entry.txt (kode top-level, tanpa main()): direktori diambil
# dari MAKEFUN_OUTPUT_DIR (default "/output"); gate karakter bounty 1-140
# — TEXT 99 karakter, jadi lolos tanpa pemotongan.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
