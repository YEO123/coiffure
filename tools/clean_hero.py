"""
Nettoie le texte incrusté dans hero-cover.jpg (titre + sous-titre + contact)
en isolant les pixels sombres dans les zones de texte puis en utilisant
l'inpainting d'OpenCV pour reconstruire le décor du salon.
"""
import cv2
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets" / "img" / "hero-cover.jpg"
DST = ROOT / "assets" / "img" / "hero-cover-clean.jpg"

img = cv2.imread(str(SRC))
if img is None:
    raise SystemExit(f"Image introuvable: {SRC}")

h, w = img.shape[:2]
print(f"Source: {w}x{h}")

# Zones où se trouve le texte (boîtes englobantes larges).
# Important: on s'arrête AVANT le visage / les tresses de la femme à droite,
# pour ne pas inpainter dans la coiffure.
text_zones = [
    # (x1, y1, x2, y2)
    (60, 40, 1960, 440),    # "Mel braids" (titre énorme)
    (60, 440, 1770, 640),   # Sous-titre "Tresses - Coiffures Femmes..."
    (60, 1280, 1700, 1500)  # Contact + TikTok/Instagram
]

# Masque global : on isole les pixels SOMBRES dans ces zones (le texte est noir
# sur un fond clair crème). Le décor clair, lui, sera préservé.
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
mask = np.zeros((h, w), dtype=np.uint8)

for (x1, y1, x2, y2) in text_zones:
    sub = gray[y1:y2, x1:x2]
    # Seuil un peu plus tolérant pour bien capturer l'anti-aliasing du texte.
    _, thr = cv2.threshold(sub, 110, 255, cv2.THRESH_BINARY_INV)
    mask[y1:y2, x1:x2] = thr

# Dilatation pour englober les anti-aliasing et les ombres autour des lettres.
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))
mask = cv2.dilate(mask, kernel, iterations=2)

# Inpainting Telea — efficace pour des textures de fond peu complexes.
result = cv2.inpaint(img, mask, inpaintRadius=12, flags=cv2.INPAINT_TELEA)

# Sauvegarde en JPG haute qualité.
cv2.imwrite(str(DST), result, [cv2.IMWRITE_JPEG_QUALITY, 92])
print(f"OK -> {DST}")
