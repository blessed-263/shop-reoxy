from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "public" / "images"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

BLACK = RGBColor(0x0A, 0x0A, 0x0A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
MUTED = RGBColor(0x76, 0x76, 0x76)
LIGHT = RGBColor(0xF2, 0xF2, 0xF2)
GRAY = RGBColor(0xC8, 0xC8, 0xC8)


def set_run(run, size=18, bold=False, color=BLACK):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = "Arial"


def add_bg(slide, color=WHITE):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()


def add_text(
    slide,
    left,
    top,
    width,
    height,
    text,
    size=18,
    bold=False,
    color=BLACK,
    align=PP_ALIGN.LEFT,
):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    set_run(run, size=size, bold=bold, color=color)
    return box


def add_lines(slide, left, top, width, height, lines, size=16, color=BLACK, bold=False):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        run = p.add_run()
        run.text = line
        set_run(run, size=size, bold=bold, color=color)
    return box


def sample_badge(slide, color=MUTED):
    add_text(
        slide,
        Inches(11.2),
        Inches(0.25),
        Inches(1.8),
        Inches(0.4),
        "SAMPLE",
        size=12,
        bold=True,
        color=color,
        align=PP_ALIGN.RIGHT,
    )


def add_image(slide, path, left, top, width=None, height=None):
    kwargs = {"image_file": str(path), "left": left, "top": top}
    if width is not None:
        kwargs["width"] = width
    if height is not None:
        kwargs["height"] = height
    return slide.shapes.add_picture(**kwargs)


# 1 Title
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, BLACK)
add_image(s, IMG / "landing.jpg", Inches(6.1), 0, height=prs.slide_height)
wash = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.7), 0, Inches(1.0), prs.slide_height)
wash.fill.solid()
wash.fill.fore_color.rgb = BLACK
wash.line.fill.background()
sample_badge(s, GRAY)
add_text(s, Inches(0.7), Inches(2.1), Inches(5.2), Inches(1.2), "REOXY SHOP", size=48, bold=True, color=WHITE)
add_text(
    s,
    Inches(0.7),
    Inches(3.4),
    Inches(5.0),
    Inches(1.4),
    "A sample concept for selling jerseys online — market by market, checkout on WhatsApp.",
    size=18,
    color=GRAY,
)
add_text(s, Inches(0.7), Inches(6.5), Inches(5.0), Inches(0.4), "SAMPLE DECK FOR SELLER REVIEW", size=11, color=MUTED)

# 2 Idea + product
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, WHITE)
sample_badge(s)
add_text(s, Inches(0.7), Inches(0.6), Inches(7), Inches(0.4), "THE IDEA", size=14, bold=True, color=MUTED)
add_text(
    s,
    Inches(0.7),
    Inches(1.2),
    Inches(6.8),
    Inches(2.2),
    "A clean online shop that makes your jerseys look premium — and sends every order straight to WhatsApp.",
    size=28,
    bold=True,
    color=BLACK,
)
add_lines(
    s,
    Inches(0.7),
    Inches(3.8),
    Inches(6.5),
    Inches(2.8),
    [
        "No complicated checkout apps.",
        "No heavy e-commerce setup.",
        "Product pages, sizes, cart, WhatsApp checkout.",
    ],
    size=18,
    color=BLACK,
)
add_image(s, IMG / "jersey-graphite.jpg", Inches(8.0), Inches(1.3), height=Inches(5.2))

# 3 Why seller
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, WHITE)
sample_badge(s)
add_text(s, Inches(0.7), Inches(0.6), Inches(11), Inches(0.4), "WHY THIS WORKS FOR THE SELLER", size=14, bold=True, color=MUTED)
points = [
    ("LOOKS EXPENSIVE", "Minimal storefront so the jersey is the product."),
    ("ORDERS ON WHATSAPP", "Checkout opens WhatsApp with item, size, qty, and total."),
    ("YOU STAY IN CONTROL", "Confirm stock, payment, and delivery yourself."),
    ("BUILT FOR REGIONS", "Each country tab only shows its own drop."),
]
for i, (title, body) in enumerate(points):
    col = i % 2
    row = i // 2
    x = 0.7 + col * 4.0
    y = 1.4 + row * 2.7
    shape = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(3.7), Inches(2.3))
    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT
    shape.line.fill.background()
    add_text(s, Inches(x + 0.25), Inches(y + 0.35), Inches(3.2), Inches(0.5), title, size=18, bold=True, color=BLACK)
    add_text(s, Inches(x + 0.25), Inches(y + 1.0), Inches(3.2), Inches(1.0), body, size=15, color=MUTED)

add_image(s, IMG / "jr-black.jpg", Inches(9.0), Inches(1.5), height=Inches(4.8))

# 4 How it works
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, WHITE)
sample_badge(s)
add_text(s, Inches(0.7), Inches(0.55), Inches(11), Inches(0.4), "HOW IT WORKS", size=14, bold=True, color=MUTED)
steps = [
    ("01", "ENTER SHOP", "Landing with one action."),
    ("02", "PICK MARKET", "SA / ZIM / KEN / BOT / ZAM."),
    ("03", "CHOOSE SIZE", "S / M / L / XL."),
    ("04", "ADD TO CART", "Customer builds the order."),
    ("05", "WHATSAPP", "Prefilled checkout message."),
]
for i, (num, title, body) in enumerate(steps):
    x = 0.55 + i * 2.5
    shape = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(1.4), Inches(2.35), Inches(2.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT
    shape.line.fill.background()
    add_text(s, Inches(x + 0.15), Inches(1.6), Inches(2.0), Inches(0.35), num, size=13, bold=True, color=MUTED)
    add_text(s, Inches(x + 0.15), Inches(2.15), Inches(2.05), Inches(0.7), title, size=16, bold=True, color=BLACK)
    add_text(s, Inches(x + 0.15), Inches(2.95), Inches(2.05), Inches(0.7), body, size=12, color=MUTED)

# mini product strip
strip = [
    IMG / "jersey-graphite.jpg",
    IMG / "jr-black.jpg",
    IMG / "jr-green.jpg",
    IMG / "jr-pink.jpg",
    IMG / "jr-sa.jpg",
    IMG / "jr-ken.jpg",
]
for i, path in enumerate(strip):
    add_image(s, path, Inches(0.7 + i * 2.05), Inches(4.4), height=Inches(2.5))

# 5 Markets with images
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, WHITE)
sample_badge(s)
add_text(s, Inches(0.7), Inches(0.55), Inches(11), Inches(0.35), "MARKETS IN THE SAMPLE", size=14, bold=True, color=MUTED)
add_text(
    s,
    Inches(0.7),
    Inches(1.0),
    Inches(12),
    Inches(0.5),
    "One shop. Local drops. No mixing stock across countries.",
    size=24,
    bold=True,
    color=BLACK,
)
market_cards = [
    ("SA", "South Africa", IMG / "jr-sa.jpg"),
    ("ZIM", "Zimbabwe", IMG / "jersey-graphite.jpg"),
    ("KEN", "Kenya", IMG / "jr-ken.jpg"),
    ("BOT", "Botswana", IMG / "jr-bot.jpg"),
    ("ZAM", "Zambia", IMG / "jr-zam.jpg"),
]
for i, (code, name, path) in enumerate(market_cards):
    x = 0.55 + i * 2.5
    add_image(s, path, Inches(x), Inches(1.9), height=Inches(3.4))
    add_text(s, Inches(x), Inches(5.5), Inches(2.3), Inches(0.4), code, size=20, bold=True, color=BLACK, align=PP_ALIGN.CENTER)
    add_text(s, Inches(x), Inches(5.95), Inches(2.3), Inches(0.35), name.upper(), size=11, color=MUTED, align=PP_ALIGN.CENTER)

# 6 Product sample gallery
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, WHITE)
sample_badge(s)
add_text(s, Inches(0.7), Inches(0.45), Inches(11), Inches(0.35), "PRODUCT SAMPLE", size=14, bold=True, color=MUTED)
add_text(s, Inches(0.7), Inches(0.85), Inches(11), Inches(0.45), "Country editions + colorways", size=26, bold=True, color=BLACK)

gallery = [
    (IMG / "jersey-graphite.jpg", "JR-01 ZIM WHITE"),
    (IMG / "jr-black.jpg", "JR-02 ZIM BLACK"),
    (IMG / "jr-green.jpg", "JR-03 ZIM GREEN"),
    (IMG / "jr-pink.jpg", "JR-04 ZIM PINK"),
    (IMG / "jr-sa.jpg", "JR-05 SA"),
    (IMG / "jr-ken.jpg", "JR-06 KEN"),
    (IMG / "jr-bot.jpg", "JR-07 BOT"),
    (IMG / "jr-zam.jpg", "JR-08 ZAM"),
]
for i, (path, label) in enumerate(gallery):
    col = i % 4
    row = i // 4
    x = 0.55 + col * 3.15
    y = 1.5 + row * 2.85
    add_image(s, path, Inches(x), Inches(y), height=Inches(2.15))
    add_text(s, Inches(x), Inches(y + 2.2), Inches(2.9), Inches(0.35), label, size=11, bold=True, color=BLACK, align=PP_ALIGN.CENTER)

# 7 WhatsApp checkout
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, BLACK)
sample_badge(s, GRAY)
add_image(s, IMG / "jr-green.jpg", Inches(8.2), Inches(1.2), height=Inches(5.2))
add_text(s, Inches(0.7), Inches(0.7), Inches(7), Inches(0.4), "CHECKOUT = WHATSAPP", size=14, bold=True, color=MUTED)
add_text(
    s,
    Inches(0.7),
    Inches(1.4),
    Inches(7.2),
    Inches(1.4),
    "The cart writes the order for you.",
    size=34,
    bold=True,
    color=WHITE,
)
add_lines(
    s,
    Inches(0.7),
    Inches(3.3),
    Inches(7),
    Inches(2.8),
    [
        "Customer hits CHECKOUT ON WHATSAPP.",
        "Message includes code, size, qty, market, total.",
        "You reply, confirm, and close the sale.",
    ],
    size=18,
    color=GRAY,
)

# 8 Look
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, WHITE)
sample_badge(s)
add_image(s, IMG / "landing.jpg", Inches(6.8), Inches(1.1), height=Inches(5.4))
add_text(s, Inches(0.7), Inches(0.7), Inches(6), Inches(0.4), "THE LOOK", size=14, bold=True, color=MUTED)
add_text(s, Inches(0.7), Inches(1.4), Inches(5.8), Inches(1.2), "Yeezy-simple. Seller-ready.", size=32, bold=True, color=BLACK)
add_lines(
    s,
    Inches(0.7),
    Inches(3.1),
    Inches(5.8),
    Inches(3.0),
    [
        "White space. Strong product photos.",
        "Almost no chrome.",
        "Made to feel serious — not like a random Instagram catalogue.",
    ],
    size=18,
    color=BLACK,
)

# 9 Needs
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, WHITE)
sample_badge(s)
add_image(s, IMG / "jr-pink.jpg", Inches(8.4), Inches(1.4), height=Inches(4.8))
add_text(s, Inches(0.7), Inches(0.7), Inches(7), Inches(0.4), "WHAT WE NEED FROM THE SELLER", size=14, bold=True, color=MUTED)
add_lines(
    s,
    Inches(0.7),
    Inches(1.5),
    Inches(7.2),
    Inches(4.8),
    [
        "1. Final jersey photos (front / back / detail)",
        "2. Official product names + sizes in stock",
        "3. Price per market",
        "4. WhatsApp business number for checkout",
        "5. Which countries launch first",
    ],
    size=22,
    color=BLACK,
)

# 10 Close
s = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(s, BLACK)
add_image(s, IMG / "jr-bot.jpg", Inches(8.0), Inches(1.2), height=Inches(5.2))
sample_badge(s, GRAY)
add_text(s, Inches(0.7), Inches(2.2), Inches(7), Inches(0.9), "SAMPLE ONLY", size=44, bold=True, color=WHITE)
add_text(
    s,
    Inches(0.7),
    Inches(3.3),
    Inches(6.8),
    Inches(1.4),
    "This deck and storefront are a concept sample to show the seller how ReOxy Shop can sell the jerseys.",
    size=16,
    color=GRAY,
)
add_text(s, Inches(0.7), Inches(5.2), Inches(6.8), Inches(0.4), "shop.reoxy.co.zw", size=16, bold=True, color=WHITE)
add_text(s, Inches(0.7), Inches(6.3), Inches(6.8), Inches(0.4), "Not a final commercial offer — for discussion.", size=12, color=MUTED)

out = ROOT / "ReOxy-Shop-Seller-Sample-v2.pptx"
prs.save(out)
desktop = Path.home() / "Desktop" / "ReOxy-Shop-Seller-Sample-v2.pptx"
desktop.write_bytes(out.read_bytes())
print(out)
print(desktop)
