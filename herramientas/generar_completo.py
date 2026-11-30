"""Genera tour-celula-completo.html: index.html con todas las imágenes de assets/
incrustadas (base64), para entregar un solo archivo.
Uso (desde la carpeta del proyecto):  python3 herramientas/generar_completo.py
"""
import base64, json, pathlib, re

raiz = pathlib.Path(__file__).resolve().parent.parent
html = (raiz / "index.html").read_text(encoding="utf-8")
assets = raiz / "assets"

embed = {}
for f in sorted(assets.iterdir()):
    if f.suffix.lower() in (".jpg", ".jpeg", ".png"):
        mime = "image/png" if f.suffix.lower() == ".png" else "image/jpeg"
        embed[f.stem] = f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()

# 1) <img src="assets/xxx.jpg"> escritos directamente en el HTML
html = re.sub(r'src="assets/([\w-]+)\.(?:jpg|png)"',
              lambda m: f'src="{embed[m.group(1)]}"' if m.group(1) in embed else m.group(0), html)

# 2) imágenes creadas desde JavaScript (función SRC) + créditos
creditos = assets / "creditos.txt"
extra = "window.EMBED = " + json.dumps(embed) + ";\n"
if creditos.exists():
    extra += "window.EMBED_CREDITOS = " + json.dumps(creditos.read_text(encoding="utf-8")) + ";\n"
html = html.replace("<script>", "<script>\n" + extra, 1)

salida = raiz / "tour-celula-completo.html"
salida.write_text(html, encoding="utf-8")
print(f"OK: {salida.name} ({salida.stat().st_size / 1e6:.1f} MB, {len(embed)} imágenes)")
