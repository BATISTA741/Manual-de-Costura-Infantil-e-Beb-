"""
Converte imagens (JPG, PNG, etc.) para WebP na pasta img/ usada pela página.

Uso:
  pip install pillow
  python converter-para-webp.py pasta_com_suas_imagens

Nomeie os arquivos originais com o mesmo nome que a página espera
(a extensão pode ser qualquer uma):
  hero, depoimento-1..3, pagina-1..6, bonus-1, bonus-2,
  mockup-oferta, selos-pagamento
Ex.: hero.jpg -> img/hero.webp
"""
import sys
from pathlib import Path
from PIL import Image

ORIGEM = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
DESTINO = Path(__file__).with_name("img")
DESTINO.mkdir(exist_ok=True)
EXT = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tif", ".tiff", ".webp"}
LARGURA_MAX = 1400  # suficiente para telas retina na coluna de 520px

for arq in sorted(ORIGEM.iterdir()):
    if arq.suffix.lower() not in EXT:
        continue
    im = Image.open(arq)
    im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
    if im.width > LARGURA_MAX:
        im = im.resize((LARGURA_MAX, round(im.height * LARGURA_MAX / im.width)), Image.LANCZOS)
    saida = DESTINO / f"{arq.stem}.webp"
    im.save(saida, "WEBP", quality=82, method=6)
    print(f"{arq.name} -> img/{saida.name} ({saida.stat().st_size // 1024} KB)")
