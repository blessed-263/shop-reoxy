"""Split Downloads country-jersey composites into shop product shots."""

from pathlib import Path

from PIL import Image

DOWNLOADS = Path(r"C:\Users\bless\Downloads")
OUT = Path(__file__).resolve().parents[1] / "public" / "images"
OUT.mkdir(parents=True, exist_ok=True)


def save(img: Image.Image, name: str) -> None:
    path = OUT / name
    rgb = img.convert("RGB")
    rgb.save(path, "JPEG", quality=92, optimize=True)
    print(f"wrote {path.name} {rgb.size}")


def split_pair(src: Path, front_name: str, back_name: str, *, front_is_right: bool = True) -> None:
    img = Image.open(src)
    w, h = img.size
    mid = w // 2
    left = img.crop((0, 0, mid, h))
    right = img.crop((mid, 0, w, h))
    back, front = (left, right) if front_is_right else (right, left)
    save(front, front_name)
    save(back, back_name)


def split_quad(src: Path, mapping: list[tuple[str, str, str]]) -> None:
    """mapping: (front_name, back_name, quadrant) where quadrant in TL TR BL BR."""
    img = Image.open(src)
    w, h = img.size
    cells = {
        "TL": img.crop((0, 0, w // 2, h // 2)),
        "TR": img.crop((w // 2, 0, w, h // 2)),
        "BL": img.crop((0, h // 2, w // 2, h)),
        "BR": img.crop((w // 2, h // 2, w, h)),
    }
    for front_name, back_name, quadrant in mapping:
        cell = cells[quadrant]
        cw, ch = cell.size
        mid = cw // 2
        back = cell.crop((0, 0, mid, ch))
        front = cell.crop((mid, 0, cw, ch))
        save(front, front_name)
        save(back, back_name)


def main() -> None:
    # Pair sheets: left=back, right=front (unless noted)
    pairs = [
        ("WhatsApp Image 2026-12-08 at 01.15.33234.jpeg", "jr-rwa.jpg", "jr-rwa-02.jpg", True),
        ("WhatsApp Image 2026-12-08 at 01.15.3345.jpeg", "jr-uga.jpg", "jr-uga-02.jpg", True),
        ("WhatsApp Image 2026-12-08 at 01.15.3224.jpeg", "jr-sle.jpg", "jr-sle-02.jpg", True),
        ("3.jpeg", "jr-mwi.jpg", "jr-mwi-02.jpg", True),
        ("WhatsApp Image 2026-12-08 at 01.15.3112.jpeg", "jr-som.jpg", "jr-som-02.jpg", True),
        # CIV + CMR descriptions had front on left
        ("WhatsApp Image 2026-12-08 at 01.15.314.jpeg", "jr-civ.jpg", "jr-civ-02.jpg", False),
        ("WhatsApp Image 2026-12-08 at 01.15.3154.jpeg", "jr-cmr.jpg", "jr-cmr-02.jpg", False),
        # New Kenya colorway (red/black) — front is on the left of the sheet
        ("WhatsApp Image 2026-12-08 at 01.15.31.jpeg", "jr-ken-alt.jpg", "jr-ken-alt-02.jpg", False),
    ]

    for filename, front, back, front_right in pairs:
        split_pair(DOWNLOADS / filename, front, back, front_is_right=front_right)

    split_quad(
        DOWNLOADS / "12333.jpeg",
        [
            ("jr-eth.jpg", "jr-eth-02.jpg", "TL"),
            ("jr-mar.jpg", "jr-mar-02.jpg", "TR"),
            ("jr-tan.jpg", "jr-tan-02.jpg", "BL"),
            ("jr-ang.jpg", "jr-ang-02.jpg", "BR"),
        ],
    )


if __name__ == "__main__":
    main()
