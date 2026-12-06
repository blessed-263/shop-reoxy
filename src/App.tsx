import { useEffect, useMemo, useState } from "react";
import landingImage from "./assets/landing.jpg";

type Country = "SA" | "ZIM" | "KEN" | "BOT" | "ZAM";
type Size = "S" | "M" | "L" | "XL";

type CartItem = {
  key: string;
  productId: string;
  code: string;
  size: Size;
  price: string;
  image: string;
  qty: number;
};

/** Update with the live ReOxy WhatsApp number (digits only, country code included). */
const WHATSAPP_NUMBER = "27000000000";

const markets: Country[] = ["SA", "ZIM", "KEN", "BOT", "ZAM"];
const sizes: Size[] = ["S", "M", "L", "XL"];

const marketMeta: Record<Country, { label: string }> = {
  SA: { label: "SOUTH AFRICA" },
  ZIM: { label: "ZIMBABWE" },
  KEN: { label: "KENYA" },
  BOT: { label: "BOTSWANA" },
  ZAM: { label: "ZAMBIA" },
};

const price = "1 000 ₽";

/** Drop new customer pics in /public/images/customers and add them here. */
const customerShots: Array<{
  id: string;
  src: string;
  place: string;
}> = [
  { id: "c-02", src: "/images/customers/02.jpg", place: "BULAWAYO" },
  { id: "c-03", src: "/images/customers/03.jpg", place: "HARARE" },
  { id: "c-04", src: "/images/customers/04.jpg", place: "JOHANNESBURG" },
  { id: "c-05", src: "/images/customers/05.jpg", place: "GWERU" },
  { id: "c-06", src: "/images/customers/06.jpg", place: "NAIROBI" },
];

const products: Array<{
  id: string;
  code: string;
  shots: string[];
  market: Country;
  price: string;
}> = [
  {
    id: "jr-01",
    code: "JR-01",
    shots: [
      "/images/jersey-graphite.jpg",
      "/images/jersey-graphite-02.jpg",
      "/images/jersey-graphite-03.jpg",
    ],
    market: "ZIM",
    price,
  },
  {
    id: "jr-02",
    code: "JR-02",
    shots: ["/images/jr-black.jpg", "/images/jr-black-02.jpg"],
    market: "ZIM",
    price,
  },
  {
    id: "jr-03",
    code: "JR-03",
    shots: ["/images/jr-green.jpg", "/images/jr-green-02.jpg"],
    market: "ZIM",
    price,
  },
  {
    id: "jr-04",
    code: "JR-04",
    shots: ["/images/jr-pink.jpg", "/images/jr-pink-02.jpg"],
    market: "ZIM",
    price,
  },
  {
    id: "jr-05",
    code: "JR-05",
    shots: ["/images/jr-sa.jpg", "/images/jr-sa-02.jpg"],
    market: "SA",
    price,
  },
  {
    id: "jr-06",
    code: "JR-06",
    shots: ["/images/jr-ken.jpg", "/images/jr-ken-02.jpg"],
    market: "KEN",
    price,
  },
  {
    id: "jr-07",
    code: "JR-07",
    shots: ["/images/jr-bot.jpg", "/images/jr-bot-02.jpg"],
    market: "BOT",
    price,
  },
  {
    id: "jr-08",
    code: "JR-08",
    shots: ["/images/jr-zam.jpg", "/images/jr-zam-02.jpg"],
    market: "ZAM",
    price,
  },
];

function buildWhatsAppCheckout(cart: CartItem[], market: Country) {
  const lines = [
    "REOXY ORDER",
    `MARKET: ${marketMeta[market].label}`,
    "",
    ...cart.map(
      (item) =>
        `${item.code} / SIZE ${item.size} / QTY ${item.qty} / ${item.price}`,
    ),
    "",
    `TOTAL QTY: ${cart.reduce((sum, item) => sum + item.qty, 0)}`,
    `TOTAL: ${cart.reduce((sum, item) => sum + item.qty, 0) * 1000} ₽`,
  ];

  return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(lines.join("\n"))}`;
}

const sendPicHref = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(
  "Hey REOXY — here's my pic wearing the jersey 🔥",
)}`;

export default function App() {
  const [entered, setEntered] = useState(false);
  const [market, setMarket] = useState<Country>("SA");
  const [zoomed, setZoomed] = useState(false);
  const [activeId, setActiveId] = useState<string | null>(null);
  const [shotIndex, setShotIndex] = useState(0);
  const [selectedSize, setSelectedSize] = useState<Size>("M");
  const [cart, setCart] = useState<CartItem[]>([]);
  const [cartOpen, setCartOpen] = useState(false);
  const [addedFlash, setAddedFlash] = useState(false);
  const [galleryOpen, setGalleryOpen] = useState<number | null>(null);

  const visibleProducts = useMemo(
    () => products.filter((product) => product.market === market),
    [market],
  );

  const activeProduct = useMemo(
    () => products.find((product) => product.id === activeId) ?? null,
    [activeId],
  );

  const cartCount = useMemo(
    () => cart.reduce((sum, item) => sum + item.qty, 0),
    [cart],
  );

  useEffect(() => {
    setShotIndex(0);
    setSelectedSize("M");
  }, [activeId]);

  useEffect(() => {
    if (!activeProduct && !cartOpen && galleryOpen === null) return;

    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === "Escape") {
        if (galleryOpen !== null) setGalleryOpen(null);
        else if (cartOpen) setCartOpen(false);
        else if (activeProduct) setActiveId(null);
      }
      if (galleryOpen !== null && customerShots.length > 0) {
        if (event.key === "ArrowRight") {
          setGalleryOpen((index) =>
            index === null ? null : (index + 1) % customerShots.length,
          );
        }
        if (event.key === "ArrowLeft") {
          setGalleryOpen((index) =>
            index === null
              ? null
              : (index - 1 + customerShots.length) % customerShots.length,
          );
        }
        return;
      }
      if (!activeProduct || cartOpen) return;
      if (event.key === "ArrowRight") {
        setShotIndex((index) => (index + 1) % activeProduct.shots.length);
      }
      if (event.key === "ArrowLeft") {
        setShotIndex(
          (index) =>
            (index - 1 + activeProduct.shots.length) %
            activeProduct.shots.length,
        );
      }
    };

    window.addEventListener("keydown", onKeyDown);
    document.body.style.overflow = "hidden";

    return () => {
      window.removeEventListener("keydown", onKeyDown);
      document.body.style.overflow = "";
    };
  }, [activeProduct, cartOpen, galleryOpen]);

  const addToCart = () => {
    if (!activeProduct) return;

    const key = `${activeProduct.id}-${selectedSize}`;
    setCart((items) => {
      const existing = items.find((item) => item.key === key);
      if (existing) {
        return items.map((item) =>
          item.key === key ? { ...item, qty: item.qty + 1 } : item,
        );
      }

      return [
        ...items,
        {
          key,
          productId: activeProduct.id,
          code: activeProduct.code,
          size: selectedSize,
          price: activeProduct.price,
          image: activeProduct.shots[0],
          qty: 1,
        },
      ];
    });

    setAddedFlash(true);
    window.setTimeout(() => setAddedFlash(false), 900);
  };

  const updateQty = (key: string, delta: number) => {
    setCart((items) =>
      items
        .map((item) =>
          item.key === key ? { ...item, qty: item.qty + delta } : item,
        )
        .filter((item) => item.qty > 0),
    );
  };

  if (!entered) {
    return (
      <section className="landing" aria-label="ReOxy shop entry">
        <div className="landing__media" aria-hidden>
          <img src={landingImage} alt="" />
          <div className="landing__veil" />
        </div>

        <div className="landing__content">
          <p className="landing__mark">SHOP.REOXY.CO.ZW</p>
          <h1 className="landing__brand">REOXY</h1>
          <button
            type="button"
            className="landing__enter"
            onClick={() => setEntered(true)}
          >
            ENTER SHOP
          </button>
        </div>
      </section>
    );
  }

  return (
    <div className={`site${zoomed ? " is-zoomed" : ""}`}>
      <header className="topbar">
        <button
          type="button"
          className={[
            "icon-btn",
            "menu-toggle",
            zoomed ? "is-zoom" : "",
            activeProduct || galleryOpen !== null ? "is-back" : "",
          ]
            .filter(Boolean)
            .join(" ")}
          aria-label={
            activeProduct || galleryOpen !== null
              ? "Back"
              : zoomed
                ? "Zoom out"
                : "Zoom in"
          }
          aria-pressed={zoomed}
          onClick={() => {
            if (galleryOpen !== null) {
              setGalleryOpen(null);
              return;
            }
            if (activeProduct) {
              setActiveId(null);
              return;
            }
            setZoomed((value) => !value);
          }}
        >
          <span className="menu-toggle__plus" aria-hidden>
            +
          </span>
          <span className="menu-toggle__back" aria-hidden>
            BACK
          </span>
        </button>

        <nav className="nav" aria-label="Primary">
          {markets.map((item) => (
            <button
              key={item}
              type="button"
              className={`nav__item${market === item ? " is-active" : ""}`}
              aria-pressed={market === item}
              onClick={() => {
                setMarket(item);
                setActiveId(null);
                setZoomed(false);
                setCartOpen(false);
                setGalleryOpen(null);
              }}
            >
              {item}
            </button>
          ))}
        </nav>

        <button
          type="button"
          className="icon-btn cart-btn"
          aria-label="Cart"
          onClick={() => setCartOpen(true)}
        >
          <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden>
            <path
              d="M6 8h12l-1 12H7L6 8zm3-3a3 3 0 0 1 6 0"
              fill="none"
              stroke="currentColor"
              strokeWidth="1.25"
            />
          </svg>
          {cartCount > 0 && <span className="cart-btn__count">{cartCount}</span>}
        </button>
      </header>

      <main>
        <section className="shop" id="shop" aria-label="Products">
          <p className="market-label">{marketMeta[market].label}</p>

          <ul className="grid">
            {visibleProducts.map((product) => (
              <li key={product.id}>
                <button
                  type="button"
                  className="product"
                  onClick={() => setActiveId(product.id)}
                >
                  <div className="product__media">
                    <img src={product.shots[0]} alt={product.code} />
                  </div>
                  <span className="product__code">{product.code}</span>
                  <span className="product__price">{product.price}</span>
                </button>
              </li>
            ))}
          </ul>

          {visibleProducts.length === 0 && (
            <p className="empty">NO STOCK IN THIS MARKET</p>
          )}
        </section>

        <section className="gallery" id="worn" aria-label="Customer gallery">
          <header className="gallery__head">
            <h2 className="gallery__title">WORN</h2>
            <p className="gallery__copy">
              REAL PICS FROM THE CREW — SEND YOURS AND WE PUT YOU UP
            </p>
          </header>

          <ul className="gallery__mosaic">
            {customerShots.map((shot, index) => (
              <li
                key={shot.id}
                className={`gallery__cell gallery__cell--${(index % 5) + 1}`}
              >
                <button
                  type="button"
                  className="gallery__shot"
                  onClick={() => setGalleryOpen(index)}
                  aria-label={`Open photo from ${shot.place}`}
                >
                  <img src={shot.src} alt={`REOXY worn in ${shot.place}`} />
                  <span className="gallery__place">{shot.place}</span>
                </button>
              </li>
            ))}

            <li className="gallery__cell gallery__cell--send">
              <a
                className="gallery__send"
                href={sendPicHref}
                target="_blank"
                rel="noreferrer"
              >
                <span className="gallery__send-mark">+</span>
                <span className="gallery__send-label">SEND YOUR PIC</span>
                <span className="gallery__send-hint">VIA WHATSAPP</span>
              </a>
            </li>
          </ul>
        </section>
      </main>

      {activeProduct && (
        <div className="pdp" role="dialog" aria-modal="true" aria-label={activeProduct.code}>
          <div className="pdp__top">
            <span className="pdp__code">{activeProduct.code}</span>
            <span className="pdp__price">{activeProduct.price}</span>
          </div>

          <div className="pdp__stage">
            <button
              type="button"
              className="pdp__nav pdp__nav--prev"
              aria-label="Previous shot"
              onClick={() =>
                setShotIndex(
                  (index) =>
                    (index - 1 + activeProduct.shots.length) %
                    activeProduct.shots.length,
                )
              }
            >
              ‹
            </button>

            <img
              src={activeProduct.shots[shotIndex]}
              alt={`${activeProduct.code} shot ${shotIndex + 1}`}
            />

            <button
              type="button"
              className="pdp__nav pdp__nav--next"
              aria-label="Next shot"
              onClick={() =>
                setShotIndex((index) => (index + 1) % activeProduct.shots.length)
              }
            >
              ›
            </button>
          </div>

          <div className="pdp__shots" aria-label="Product shots">
            {activeProduct.shots.map((shot, index) => (
              <button
                key={shot}
                type="button"
                className={`pdp__thumb${shotIndex === index ? " is-active" : ""}`}
                onClick={() => setShotIndex(index)}
                aria-label={`Shot ${index + 1}`}
                aria-pressed={shotIndex === index}
              >
                <img src={shot} alt="" />
              </button>
            ))}
          </div>

          <div className="pdp__buy">
            <p className="pdp__label">SIZE</p>
            <div className="sizes" role="group" aria-label="Size">
              {sizes.map((size) => (
                <button
                  key={size}
                  type="button"
                  className={`sizes__btn${selectedSize === size ? " is-active" : ""}`}
                  aria-pressed={selectedSize === size}
                  onClick={() => setSelectedSize(size)}
                >
                  {size}
                </button>
              ))}
            </div>

            <button type="button" className="pdp__add" onClick={addToCart}>
              {addedFlash ? "ADDED" : "ADD TO CART"}
            </button>
          </div>
        </div>
      )}

      {galleryOpen !== null && customerShots[galleryOpen] && (
        <div
          className="gallery-view"
          role="dialog"
          aria-modal="true"
          aria-label="Customer photo"
        >
          {customerShots.length > 1 && (
            <button
              type="button"
              className="gallery-view__nav gallery-view__nav--prev"
              aria-label="Previous photo"
              onClick={() =>
                setGalleryOpen(
                  (index) =>
                    index === null
                      ? null
                      : (index - 1 + customerShots.length) %
                        customerShots.length,
                )
              }
            >
              ‹
            </button>
          )}

          <figure className="gallery-view__figure">
            <img
              src={customerShots[galleryOpen].src}
              alt={`REOXY worn in ${customerShots[galleryOpen].place}`}
            />
            <figcaption>{customerShots[galleryOpen].place}</figcaption>
          </figure>

          {customerShots.length > 1 && (
            <button
              type="button"
              className="gallery-view__nav gallery-view__nav--next"
              aria-label="Next photo"
              onClick={() =>
                setGalleryOpen((index) =>
                  index === null ? null : (index + 1) % customerShots.length,
                )
              }
            >
              ›
            </button>
          )}
        </div>
      )}

      {cartOpen && (
        <div className="cart" role="dialog" aria-modal="true" aria-label="Cart">
          <div className="cart__top">
            <button
              type="button"
              className="icon-btn"
              aria-label="Close cart"
              onClick={() => setCartOpen(false)}
            >
              ×
            </button>
            <span>CART / {cartCount}</span>
            <span />
          </div>

          {cart.length === 0 ? (
            <p className="cart__empty">CART IS EMPTY</p>
          ) : (
            <>
              <ul className="cart__list">
                {cart.map((item) => (
                  <li key={item.key} className="cart__item">
                    <img src={item.image} alt={item.code} />
                    <div className="cart__meta">
                      <span>
                        {item.code} — {item.size}
                      </span>
                      <span>{item.price}</span>
                      <div className="cart__qty">
                        <button
                          type="button"
                          aria-label="Decrease quantity"
                          onClick={() => updateQty(item.key, -1)}
                        >
                          −
                        </button>
                        <span>{item.qty}</span>
                        <button
                          type="button"
                          aria-label="Increase quantity"
                          onClick={() => updateQty(item.key, 1)}
                        >
                          +
                        </button>
                      </div>
                    </div>
                  </li>
                ))}
              </ul>

              <a
                className="cart__checkout"
                href={buildWhatsAppCheckout(cart, market)}
                target="_blank"
                rel="noreferrer"
              >
                CHECKOUT ON WHATSAPP
              </a>
            </>
          )}
        </div>
      )}

      <a
        className="whatsapp"
        href={
          cart.length > 0
            ? buildWhatsAppCheckout(cart, market)
            : `https://wa.me/${WHATSAPP_NUMBER}`
        }
        target="_blank"
        rel="noreferrer"
        aria-label="WhatsApp"
      >
        <svg viewBox="0 0 24 24" width="28" height="28" aria-hidden>
          <path
            d="M12 3.5a8 8 0 0 0-6.9 12.1L4 20.5l5.1-1.3A8 8 0 1 0 12 3.5Z"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.35"
            strokeLinejoin="round"
          />
          <path
            d="M9.2 9.1c.2-.4.4-.4.6-.4h.5c.2 0 .4.1.5.4l.6 1.4c.1.2 0 .4-.1.6l-.3.4c-.1.1-.1.3 0 .4.3.5.8 1 1.3 1.3.1.1.3.1.4 0l.4-.3c.2-.1.4-.2.6-.1l1.4.6c.3.1.4.3.4.5v.5c0 .2 0 .4-.4.6-.4.2-1 .4-1.6.3-1.5-.2-3.1-1.2-4.2-2.4-1.1-1.1-1.9-2.6-2-4.1 0-.6.2-1.2.4-1.6Z"
            fill="none"
            stroke="currentColor"
            strokeWidth="1.35"
            strokeLinejoin="round"
          />
        </svg>
      </a>
    </div>
  );
}
