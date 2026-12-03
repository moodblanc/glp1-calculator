"""Build a 1200x630 Open Graph share image for the GLP-1 calculator page."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1200, 630
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"


def f(size):
    return ImageFont.truetype(FONT, size)


# --- background: vertical gradient ------------------------------------------
img = Image.new("RGB", (W, H), "#0b1120")
px = img.load()
top, bottom = (12, 18, 32), (24, 35, 56)
for y in range(H):
    t = y / (H - 1)
    row = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    for x in range(W):
        px[x, y] = row

# --- soft blue glow in two corners ------------------------------------------
mask = Image.new("L", (W, H), 0)
md = ImageDraw.Draw(mask)
md.ellipse((700, -320, 1560, 540), fill=110)
md.ellipse((-420, 340, 340, 1100), fill=70)
mask = mask.filter(ImageFilter.GaussianBlur(130))
blue = Image.new("RGB", (W, H), (37, 99, 235))
img = Image.composite(blue, img, mask.point(lambda v: int(v * 0.45)))

d = ImageDraw.Draw(img)


# --- helpers -----------------------------------------------------------------
def text(xy, s, size, fill, bold=False):
    d.text(xy, s, font=f(size), fill=fill,
           stroke_width=(1 if bold else 0), stroke_fill=fill)


def pill(xy, s, size, fg, bg, padx=18, pady=9):
    x, y = xy
    bb = d.textbbox((0, 0), s, font=f(size))
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    d.rounded_rectangle((x, y, x + w + padx * 2, y + h + pady * 2),
                        radius=(h + pady * 2) // 2, fill=bg)
    d.text((x + padx - bb[0], y + pady - bb[1]), s, font=f(size), fill=fg)
    return x + w + padx * 2


# --- left column -------------------------------------------------------------
LX = 72
end = pill((LX, 62), "약사 검증 · GLP-1 복용 도우미", 24, "#93c5fd", "#1e2f4d")
pill((end + 14, 62), "무료 계산기", 24, "#6ee7b7", "#10362d")

text((LX, 136), "위고비·마운자로", 72, "#f8fafc", bold=True)
text((LX, 230), "스케줄 & 비용 계산기", 72, "#f8fafc", bold=True)
d.rounded_rectangle((LX + 2, 330, LX + 116, 338), radius=4, fill="#3b82f6")

text((LX, 362), "첫 주사일만 입력하면 표준 증량 일정,", 30, "#cbd5e1")
text((LX, 404), "주사 부위 로테이션, 총 예상 비용이 바로.", 30, "#cbd5e1")

chip_y = 496
cx = LX
for label in ("4주마다 1펜", "16주 기준", "자동 계산"):
    bb = d.textbbox((0, 0), label, font=f(26))
    w = bb[2] - bb[0] + 36
    d.rounded_rectangle((cx, chip_y, cx + w, chip_y + 46), radius=12,
                        fill="#16233a", outline="#2b3d5c", width=2)
    d.text((cx + 18 - bb[0], chip_y + 9 - bb[1]), label, font=f(26), fill="#dbeafe")
    cx += w + 12

text((LX, 566), "moodblanc.github.io/glp1-calculator", 22, "#7c8aa5")

# --- right card: 16-week titration preview ----------------------------------
CX, CY, CW, CH = 758, 150, 374, 372
d.rounded_rectangle((CX, CY, CX + CW, CY + CH), radius=24,
                    fill="#111b2e", outline="#2b3d5c", width=2)
text((CX + 28, CY + 24), "16주 표준 증량 예시", 26, "#f1f5f9", bold=True)
text((CX + 28, CY + 62), "위고비 기준 · 4주마다 1단계", 20, "#8fa2bd")

rows = [("1~4주", "0.25 mg"), ("5~8주", "0.5 mg"), ("9~12주", "1.0 mg"), ("13~16주", "1.7 mg")]
ry = CY + 104
for i, (wk, dose) in enumerate(rows):
    d.rounded_rectangle((CX + 24, ry, CX + CW - 24, ry + 56), radius=12,
                        fill="#16233a" if i % 2 == 0 else "#131d31")
    d.text((CX + 40, ry + 14), wk, font=f(22), fill="#94a3b8")
    bb = d.textbbox((0, 0), dose, font=f(24))
    tw = bb[2] - bb[0]
    d.rounded_rectangle((CX + CW - 42 - tw - 26, ry + 11, CX + CW - 40, ry + 45),
                        radius=17, fill="#1e3a8a")
    d.text((CX + CW - 40 - tw - 13, ry + 13 - bb[1]), dose, font=f(24), fill="#bfdbfe")
    ry += 62

img.save(__file__.rsplit("/",1)[0] + "/../og-image.png", "PNG", optimize=True)
print("saved", img.size)
