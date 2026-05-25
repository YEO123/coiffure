"""
Nettoie salon-ambiance.jpg : retire le texte BLANC incrusté dans la
moitié basse de l'image (vraie photo de salon avec une cliente en
cornrows). Comme le texte est CLAIR sur fond plutôt FONCÉ, on inverse
la logique : on isole les pixels très clairs des zones de texte.
"""
import cv2
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets" / "img" / "salon-ambiance.jpg"
DST = ROOT / "assets" / "img" / "hero-salon-clean.jpg"

img = cv2.imread(str(SRC))
if img is None:
    raise SystemExit(f"Image introuvable: {SRC}")

h, w = img.shape[:2]
print(f"Source: {w}x{h}")

# Image 2752x1536. Le texte occupe ~55-95% en hauteur, centré horizontalement.
# On définit des zones larges autour du texte.
text_zones = [
    # (x1, y1, x2, y2)
    (420, 760, 2330, 1110),   # "Mel braids" (gros titre blanc)
    (380, 1090, 2380, 1240),  # Sous-titre "Tresses - Coiffures dames..."
    (300, 1230, 2480, 1530),  # Contact + TikTok/Instagram (plus large)
]

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
mask = np.zeros((h, w), dtype=np.uint8)

for (x1, y1, x2, y2) in text_zones:
    sub = gray[y1:y2, x1:x2]
    # Texte BLANC : seuil un peu plus permissif pour attraper l'anti-aliasing.
    _, thr = cv2.threshold(sub, 185, 255, cv2.THRESH_BINARY)
    mask[y1:y2, x1:x2] = thr

# Dilatation pour englober l'anti-aliasing et l'ombre portée des lettres.
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))
mask = cv2.dilate(mask, kernel, iterations=3)

# Inpainting Telea — radius un peu plus large car les lettres sont épaisses.
result = cv2.inpaint(img, mask, inpaintRadius=14, flags=cv2.INPAINT_TELEA)

cv2.imwrite(str(DST), result, [cv2.IMWRITE_JPEG_QUALITY, 92])
print(f"OK -> {DST}")
