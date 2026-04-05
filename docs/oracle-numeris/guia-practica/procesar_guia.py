from PIL import Image
import numpy as np
import os

IMG_PATH = r'C:\Users\rodri\Workspace\GitHub\trading-view-indicadores\docs\oracle-numeris\guia-practica\guia-practica-completa.jpg'
OUT_DIR = r'C:\Users\rodri\Workspace\GitHub\trading-view-indicadores\docs\oracle-numeris\guia-practica\paginas'
PDF_PATH = r'C:\Users\rodri\Workspace\GitHub\trading-view-indicadores\docs\oracle-numeris\guia-practica\guia-oracle-numeris.pdf'

# Umbral de brillo para detectar publicidad (fondo claro >= 200)
BRILLO_AD = 200
# Mínimo de filas oscuras consecutivas para considerar una "página" válida
MIN_PAGE_HEIGHT = 400

os.makedirs(OUT_DIR, exist_ok=True)

img = Image.open(IMG_PATH)
arr = np.array(img)
total_rows = arr.shape[0]

print(f"Imagen: {img.size[0]}x{total_rows}px")

# Calcular brillo promedio por fila
row_brightness = arr.mean(axis=(1, 2))

# Detectar bloques: True = publicidad (claro), False = contenido (oscuro)
is_ad = row_brightness >= BRILLO_AD

# Encontrar rangos de contenido (bloques oscuros continuos)
content_blocks = []
in_content = False
start = 0

for i in range(total_rows):
    if not is_ad[i] and not in_content:
        in_content = True
        start = i
    elif is_ad[i] and in_content:
        in_content = False
        height = i - start
        if height >= MIN_PAGE_HEIGHT:
            content_blocks.append((start, i))
if in_content:
    height = total_rows - start
    if height >= MIN_PAGE_HEIGHT:
        content_blocks.append((start, total_rows))

print(f"\nBloques de contenido detectados: {len(content_blocks)}")
for i, (s, e) in enumerate(content_blocks):
    print(f"  Bloque {i+1}: filas {s}-{e} ({e-s}px alto)")

# Guardar cada bloque como imagen individual
page_images = []
for i, (start, end) in enumerate(content_blocks):
    crop = img.crop((0, start, img.width, end))
    page_path = os.path.join(OUT_DIR, f'pagina-{i+1:02d}.jpg')
    crop.save(page_path, 'JPEG', quality=95)
    page_images.append(crop.convert('RGB'))
    print(f"Guardada: pagina-{i+1:02d}.jpg ({img.width}x{end-start}px)")

# Generar PDF
if page_images:
    first = page_images[0]
    rest = page_images[1:]
    first.save(PDF_PATH, save_all=True, append_images=rest)
    print(f"\nPDF generado: {PDF_PATH}")
    print(f"Total de páginas: {len(page_images)}")
else:
    print("No se encontraron bloques de contenido.")
