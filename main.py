# Тренировочная версия модуля 2 на реальных данных заказчика, без базы данных.
# Когда база будет готова, заменим только тело load_catalog() на запрос к PostgreSQL.
import tkinter as tk
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

from PIL import Image, ImageTk

RESOURCES_DIR = Path(__file__).resolve().parent / "resources"
IMAGES_DIR = RESOURCES_DIR / "images"
FONT = "Calibri"
COLORS = {
    "background": "#FFFFFF",
    "secondary": "#D2F6E7",
    "accent": "#70B2AF",
    "accent_dark": "#4E8F8C",
    "highlight": "#FF8080",
    "text": "#1F3B39",
    "text_on_highlight": "#5A1414",
    "muted": "#4A6663",
    "border": "#BFE8DC",
}
LOGO_NAMES = ["Чудо Обувь.png", "logo.png"]
ICON_NAMES = ["Чудо Обувь.ico", "icon.ico"]
PLACEHOLDER_NAME = "picture.png"
LOW_STOCK_LIMIT = 3
DISCOUNT_RATE = Decimal("0.25")
WRAP_WIDTH = 560

LOCAL_PRODUCTS = [
    {"category": "Детская обувь", "subcategory": "Кроссовки", "image_path": "IMG_KS_195217.png", "product_name": "Кроссовки детские «Звёздочка» экокожа", "manufacturer": "Малыш-Спорт", "composition": "Верх — экокожа (полиуретан на хлопковой основе), подкладка — хлопок 100%, подошва — ПВХ", "base_price": Decimal("2190"), "total_quantity": 120, "last_order_date": date(2026, 4, 25)},
    {"category": "Детская обувь", "subcategory": "Кроссовки", "image_path": "IMG_KS_195213.png", "product_name": "Кроссовки детские «Гонщик» экокожа", "manufacturer": "Топ-Топ", "composition": "Верх — экокожа (микрофибра), подкладка — текстиль сетчатый (полиэстер), подошва — термопластичная резина (ТЭП)", "base_price": Decimal("2490"), "total_quantity": 4, "last_order_date": date(2026, 5, 5)},
    {"category": "Детская обувь", "subcategory": "Кроссовки", "image_path": "IMG_KS_195222.png", "product_name": "Кроссовки детские «Радуга» экокожа перфорированная", "manufacturer": "Лапушка", "composition": "Верх — экокожа перфорированная, вставки — нейлон, стелька — ортопедическая с латексной подушкой, подошва — ЭВА", "base_price": Decimal("1990"), "total_quantity": 60, "last_order_date": None},
    {"category": "Детская обувь", "subcategory": "Сапоги", "image_path": "IMG_KB_185501.png", "product_name": "Сапожки детские «Снежинка» зимние на меху", "manufacturer": "Тёплые ножки", "composition": "Верх — экокожа морозостойкая, утеплитель — искусственный мех (акрил 70%, полиэстер 30%), подкладка — флис, подошва — термоэластопласт (ТЭП)", "base_price": Decimal("3490"), "total_quantity": 30, "last_order_date": None},
    {"category": "Детская обувь", "subcategory": "Сапоги", "image_path": "IMG_KB_164816.png", "product_name": "Сапожки детские «Медвежонок» демисезонные непромокаемые", "manufacturer": "Северята", "composition": "Верх — плащёвая ткань с водоотталкивающей пропиткой (полиэстер 100%), отделка — экокожа, подкладка — микрофибра, мембрана — AirTex, подошва — резина", "base_price": Decimal("3190"), "total_quantity": 15, "last_order_date": date(2026, 5, 5)},
    {"category": "Детская обувь", "subcategory": "Сапоги", "image_path": "IMG_KB_164811.png", "product_name": "Сапожки детские «Принцесса» кожаные", "manufacturer": "Весна", "composition": "Верх — натуральная кожа (КРС), подкладка — шерсть натуральная (70%), байка (30%), стелька — войлочная, подошва — полиуретан", "base_price": Decimal("4290"), "total_quantity": 12, "last_order_date": date(2026, 4, 25)},
    {"category": "Детская обувь", "subcategory": "Босоножки", "image_path": "IMG_KSd_195207.png", "product_name": "Сандалии детские «Пчёлка» ортопедические летние", "manufacturer": "Здоровый шаг", "composition": "Верх — нубук натуральный, подкладка — кожа растительного дубления, стелька — анатомическая с супинатором (латекс + пробка), подошва — каучук", "base_price": Decimal("2790"), "total_quantity": 16, "last_order_date": date(2026, 4, 2)},
    {"category": "Детская обувь", "subcategory": "Босоножки", "image_path": "IMG_KSd_185508.png", "product_name": "Сандалии детские «Морячок» текстильные с фиксатором", "manufacturer": "Карапуз", "composition": "Верх — джинсовая ткань (хлопок 100%), окантовка — искусственная кожа, подкладка — хлопок, подошва — ЭВА лёгкая", "base_price": Decimal("1690"), "total_quantity": 28, "last_order_date": date(2026, 4, 25)},
    {"category": "Детская обувь", "subcategory": "Туфли", "image_path": "IMG_KSho_185512.png", "product_name": "Туфли детские «Бантик» лаковые праздничные", "manufacturer": "Маленький франт", "composition": "Верх — искусственная лаковая кожа (ПВХ), носок усиленный — термопластичный полиуретан, подкладка — кожа искусственная дышащая, стелька — анатомическая с амортизацией, подошва — полиуретан", "base_price": Decimal("2390"), "total_quantity": 21, "last_order_date": None},
    {"category": "Женская обувь", "subcategory": "Сапоги", "image_path": "IMG_WB_170905.png", "product_name": "Сапоги зимние натуральная кожа", "manufacturer": "Барбари", "composition": "Верх — натуральная кожа, подкладка — евромех, натуральный мех, текстильный утеплитель, подошва — резина", "base_price": Decimal("25000"), "total_quantity": 24, "last_order_date": date(2026, 4, 5)},
    {"category": "Женская обувь", "subcategory": "Сапоги", "image_path": "IMG_WB_170859.png", "product_name": "Сапоги осенние натуральная кожа", "manufacturer": "Барбари", "composition": "Верх — натуральная кожа, подкладка — текстильный утеплитель, стелька — текстиль, подошва — ТПР", "base_price": Decimal("15000"), "total_quantity": 4, "last_order_date": date(2026, 4, 12)},
    {"category": "Женская обувь", "subcategory": "Сапоги", "image_path": "IMG_WB_170906.png", "product_name": "Сапоги трубы демисезонные замшевые", "manufacturer": "Твой комфорт", "composition": "Верх — натуральная замша, утепленные, тракторная подошва, стелька — байка, подошва — резина", "base_price": Decimal("17000"), "total_quantity": 15, "last_order_date": date(2026, 4, 8)},
    {"category": "Женская обувь", "subcategory": "Босоножки", "image_path": "IMG_WSd_174332.png", "product_name": "Босоножки «Песчаный берег» коричневые", "manufacturer": "Стиль и комфорт", "composition": "Верх — 100% козья кожа, подкладка — 100% кожа; подошва: 100% кожа", "base_price": Decimal("7500"), "total_quantity": 50, "last_order_date": date(2026, 4, 5)},
    {"category": "Женская обувь", "subcategory": "Босоножки", "image_path": "IMG_WSd_185156.png", "product_name": "Женские босоножки «Черный кофе» со скульптурным каблуком", "manufacturer": "Кожевенные традиции", "composition": "Верх — кожа собственного производств, подкладка — кожа; подошва: резина", "base_price": Decimal("5600"), "total_quantity": 3, "last_order_date": None},
    {"category": "Женская обувь", "subcategory": "Босоножки", "image_path": "IMG_WSd_185551.png", "product_name": "Босоножки женские «Летний бриз»", "manufacturer": "Модный силуэт", "composition": "Верх — натуральная кожа, подкладка — натуральная кожа, подошва — кожа", "base_price": Decimal("7130"), "total_quantity": 69, "last_order_date": date(2026, 5, 8)},
    {"category": "Женская обувь", "subcategory": "Туфли", "image_path": "IMG_WSho_174409.png", "product_name": "Демисезонные туфли натуральная кожа", "manufacturer": "Модный силуэт", "composition": "Верх — натуральная овечья кожа, подкладка и стелька — натуральная овечья кожа, подошва — резина", "base_price": Decimal("12340"), "total_quantity": 75, "last_order_date": date(2026, 5, 8)},
    {"category": "Женская обувь", "subcategory": "Туфли", "image_path": "IMG_WSho_185202.png", "product_name": "Туфли женские натуральная кожа с металлическими вставками", "manufacturer": "Кожевенные традиции", "composition": "Верх — натуральная телячьей кожа, металлическая пряжка, подкладка и стелька — натуральная овечья кожа, подошва — резина", "base_price": Decimal("7757"), "total_quantity": 16, "last_order_date": date(2026, 4, 12)},
    {"category": "Женская обувь", "subcategory": "Туфли", "image_path": "IMG_WSho_185545.png", "product_name": "Туфли классические лодочки натуральная кожа", "manufacturer": "Стиль и комфорт", "composition": "Верх — натуральная кожа, подкладка и стелька — натуральная кожа, подошва — тунит", "base_price": Decimal("7550"), "total_quantity": 18, "last_order_date": date(2026, 5, 8)},
    {"category": "Женская обувь", "subcategory": "Кроссовки", "image_path": "IMG_WS_174110.png", "product_name": "Кроссовки белые с оранжевым и красным", "manufacturer": "Топ-Топ", "composition": "Верх — 70% кожа, 30% текстиль, подкладка — текстиль, подошва — резина", "base_price": Decimal("9450"), "total_quantity": 4, "last_order_date": None},
    {"category": "Женская обувь", "subcategory": "Кроссовки", "image_path": "IMG_WS_185528.png", "product_name": "Кроссовки летние кожаные", "manufacturer": "Топ-Топ", "composition": "Верх — 87% кожа, 11% текстиль, 2% синтетика; подкладка: 100% текстиль; подошва: резина, пластик", "base_price": Decimal("8565"), "total_quantity": 20, "last_order_date": date(2026, 4, 8)},
    {"category": "Женская обувь", "subcategory": "Кроссовки", "image_path": "IMG_WS_185535.png", "product_name": "Кроссовки кожаные", "manufacturer": "Стиль и комфорт", "composition": "Верх — натуральная кожа, подкладка — кожа, подошва — полиуретан", "base_price": Decimal("8765"), "total_quantity": 64, "last_order_date": date(2026, 5, 8)},
    {"category": "Женская обувь", "subcategory": "Кроссовки", "image_path": "IMG_WS_185538.png", "product_name": "Кроссовки «Стиль и комфорт»", "manufacturer": "Стиль и комфорт", "composition": "Верх — 70% кожа, 20% полиамид, 10% полиуретан; подкладка — текстиль, подошва — ТПУ", "base_price": Decimal("7795"), "total_quantity": 6, "last_order_date": date(2026, 4, 8)},
    {"category": "Мужская обувь", "subcategory": "Кроссовки", "image_path": "IMG_MS_185531.png", "product_name": "Кроссовки для бега «Драйв»", "manufacturer": "Азимут", "composition": "Верх — сетка, подкладка — текстиль, подошва — резина", "base_price": Decimal("6550"), "total_quantity": 72, "last_order_date": date(2026, 4, 28)},
    {"category": "Мужская обувь", "subcategory": "Кроссовки", "image_path": "IMG_MS_185532.png", "product_name": "Кроссовки «Азимут Бег»", "manufacturer": "Азимут", "composition": "Верх — 6% кожа, 29% текстиль, 15% полимерные материалы; подкладка — 100% текстиль; подошва — полимерные материалы, резина", "base_price": Decimal("7890"), "total_quantity": 300, "last_order_date": date(2026, 4, 28)},
    {"category": "Мужская обувь", "subcategory": "Кроссовки", "image_path": "IMG_MS_185533.png", "product_name": "Кроссовки", "manufacturer": "Топ-Топ", "composition": "Верх — 56% кожа, 29% текстиль, 15% полимерные материалы; подкладка — 100% текстиль; подошва — полимерные материалы, резина", "base_price": Decimal("9567"), "total_quantity": 9, "last_order_date": date(2026, 4, 18)},
    {"category": "Мужская обувь", "subcategory": "Туфли", "image_path": "IMG_MSho_190514.png", "product_name": "Черные туфли в классическом стиле — база для деловых образов", "manufacturer": "Барбари", "composition": "Верх — натуральная кожа, подкладка — текстиль, стелька — натуральная кожа, подошва — резина", "base_price": Decimal("24569"), "total_quantity": 69, "last_order_date": date(2026, 4, 22)},
    {"category": "Мужская обувь", "subcategory": "Туфли", "image_path": "IMG_MSho_190518.png", "product_name": "Туфли мужские светлые классика демисезонные", "manufacturer": "Берестов", "composition": "Верх — натуральная кожа, подкладка — текстиль, стелька — натуральная кожа, подошва — ТЭП", "base_price": Decimal("10155"), "total_quantity": 45, "last_order_date": None},
    {"category": "Мужская обувь", "subcategory": "Туфли", "image_path": "IMG_MSho_191612.png", "product_name": "Туфли из натуральной кожи", "manufacturer": "Берестов", "composition": "Верх — натуральная кожа, подкладка — натуральная кожа, стелька — натуральная кожа, подошва — резина", "base_price": Decimal("25625"), "total_quantity": 3, "last_order_date": date(2026, 4, 28)},
    {"category": "Мужская обувь", "subcategory": "Ботинки", "image_path": "IMG_MB_174349.png", "product_name": "Ботинки мужские демисезонные", "manufacturer": "Барбари", "composition": "Верх — натуральная кожа, подкладка — текстиль, подошва — искусственный материал", "base_price": Decimal("21500"), "total_quantity": 2, "last_order_date": date(2026, 4, 18)},
    {"category": "Мужская обувь", "subcategory": "Ботинки", "image_path": "IMG_MB_191200.png", "product_name": "Ботинки черные из натуральной кожи", "manufacturer": "Кожевенные традиции", "composition": "Верх — натуральная кожа, подкладка — ворсин, стелька — ворсин, подошва — тунит", "base_price": Decimal("14567"), "total_quantity": 40, "last_order_date": date(2026, 4, 22)},
    {"category": "Мужская обувь", "subcategory": "Ботинки", "image_path": "IMG_MB_191205.png", "product_name": "Ботинки зимние классические", "manufacturer": "Барбари", "composition": "Верх — натуральная кожа, подкладка — натуральный мех, стелька — натуральный мех, подошва — ТЭП", "base_price": Decimal("15670"), "total_quantity": 60, "last_order_date": date(2026, 4, 22)},
]


def was_ordered_last_month(last_order_date, today):
    """Заказ попадал в предыдущий календарный месяц относительно today?"""
    if last_order_date is None:
        return False
    month_start = today.replace(day=1)
    prev_start = (month_start - timedelta(days=1)).replace(day=1)
    return prev_start <= last_order_date < month_start


def calculate_price_with_discount(base_price, ordered_last_month):
    """Скидка 25% — только если товар не заказывали в предыдущем календарном месяце."""
    if ordered_last_month:
        return base_price
    discounted = base_price * (Decimal("1") - DISCOUNT_RATE)
    return discounted.quantize(Decimal("0.01"))


def load_catalog():
    catalog = []
    for row in LOCAL_PRODUCTS:
        product = dict(row)
        product["ordered_last_month"] = was_ordered_last_month(product["last_order_date"], date.today())
        product["has_discount"] = not product["ordered_last_month"]
        product["price_with_discount"] = calculate_price_with_discount(product["base_price"], product["ordered_last_month"])
        catalog.append(product)
    return catalog


def find_resource(names):
    for name in names:
        path = RESOURCES_DIR / name
        if path.is_file():
            return path
    return None


def find_product_image(image_name):
    if not image_name:
        return None
    direct = IMAGES_DIR / image_name
    if direct.is_file():
        return direct
    # Файл может иметь другое расширение — ищем по имени без расширения.
    stem = Path(image_name).stem
    matches = list(IMAGES_DIR.glob(f"{stem}.*"))
    if matches:
        return matches[0]
    return None


def load_photo(image_name, size=(100, 100)):
    path = find_product_image(image_name)
    if path is None:
        # Нет фото товара или файл недоступен — заглушка из ресурсов.
        placeholder = RESOURCES_DIR / PLACEHOLDER_NAME
        path = placeholder if placeholder.is_file() else None
    try:
        if path is None:
            image = Image.new("RGB", size, COLORS["secondary"])
        else:
            image = Image.open(path)
            image.thumbnail(size)
    except OSError:
        image = Image.new("RGB", size, COLORS["secondary"])
    return ImageTk.PhotoImage(image)


def format_price(value):
    text = f"{value:,.2f}"
    text = text.replace(",", " ")
    text = text.replace(".", ",")
    return text + " ₽"


def build_card(parent, product):
    total_pairs = product["total_quantity"]
    low_stock = total_pairs <= LOW_STOCK_LIMIT
    bg = COLORS["highlight"] if low_stock else COLORS["background"]
    text_color = COLORS["text_on_highlight"] if low_stock else COLORS["text"]
    muted_color = COLORS["text_on_highlight"] if low_stock else COLORS["muted"]
    price_color = COLORS["text_on_highlight"] if low_stock else COLORS["accent_dark"]
    card = tk.Frame(parent, bg=bg, highlightbackground=COLORS["border"], highlightthickness=1, padx=12, pady=10)
    card.columnconfigure(1, weight=1)
    photo = load_photo(product["image_path"])
    image_label = tk.Label(card, image=photo, bg=bg)
    image_label.image = photo
    image_label.grid(row=0, column=0, sticky="nw", padx=(0, 14))
    info = tk.Frame(card, bg=bg)
    info.grid(row=0, column=1, sticky="nw", padx=(6, 0))
    category_text = product["category"]
    if product["subcategory"]:
        category_text = f"{category_text} · {product['subcategory']}"
    tk.Label(info, text=category_text, font=(FONT, 11, "bold"), bg=bg, fg=muted_color).pack(anchor="w")
    tk.Label(info, text=product["product_name"], font=(FONT, 14, "bold"), bg=bg, fg=text_color, wraplength=WRAP_WIDTH, justify="left").pack(anchor="w")
    tk.Label(info, text=f"Производство: {product['manufacturer']}", font=(FONT, 12), bg=bg, fg=text_color).pack(anchor="w")
    tk.Label(info, text=f"Состав: {product['composition']}", font=(FONT, 11), bg=bg, fg=text_color, wraplength=WRAP_WIDTH, justify="left").pack(anchor="w")
    tk.Label(info, text=f"Количество пар: {total_pairs}", font=(FONT, 12, "bold"), bg=bg, fg=text_color).pack(anchor="w", pady=(4, 0))
    price_frame = tk.Frame(card, bg=bg)
    price_frame.grid(row=0, column=2, sticky="ne", padx=(14, 0))
    tk.Label(price_frame, text="Цена за пару", font=(FONT, 9), bg=bg, fg=muted_color).pack(anchor="e")
    if product["has_discount"]:
        tk.Label(price_frame, text=format_price(product["base_price"]), font=(FONT, 11, "overstrike"), bg=bg, fg=muted_color).pack(anchor="e")
        tk.Label(price_frame, text=format_price(product["price_with_discount"]), font=(FONT, 16, "bold"), bg=bg, fg=price_color).pack(anchor="e")
        tk.Label(price_frame, text="Скидка 25%", font=(FONT, 10, "bold"), bg=COLORS["accent"], fg="#FFFFFF", padx=6).pack(anchor="e", pady=(4, 0))
    else:
        tk.Label(price_frame, text=format_price(product["base_price"]), font=(FONT, 16, "bold"), bg=bg, fg=text_color).pack(anchor="e")
    return card


def refresh_catalog(canvas, inner, count_label):
    for child in inner.winfo_children():
        child.destroy()
    catalog = load_catalog()
    for product in catalog:
        card = build_card(inner, product)
        card.pack(fill="x", padx=14, pady=6)
    count_label.configure(text=f"Моделей: {len(catalog)}")
    canvas.yview_moveto(0)


def main():
    root = tk.Tk()
    root.title("Чудо Обувь — Каталог товаров")
    root.geometry("1000x700")
    root.configure(bg=COLORS["background"])
    icon_path = find_resource(ICON_NAMES)
    if icon_path is not None:
        try:
            root.iconbitmap(str(icon_path))
        except tk.TclError:
            pass
    header = tk.Frame(root, bg=COLORS["secondary"])
    header.pack(fill="x")
    logo_shown = False
    logo_path = find_resource(LOGO_NAMES)
    if logo_path is not None:
        try:
            logo_image = Image.open(logo_path)
            # thumbnail сохраняет пропорции — логотип не искажается.
            logo_image.thumbnail((300, 56))
            logo_photo = ImageTk.PhotoImage(logo_image)
            logo_label = tk.Label(header, image=logo_photo, bg=COLORS["secondary"])
            logo_label.image = logo_photo
            logo_label.pack(side="left", padx=(16, 12), pady=12)
            logo_shown = True
        except OSError:
            logo_shown = False
    if not logo_shown:
        tk.Label(header, text="Чудо Обувь", font=(FONT, 18, "bold"), bg=COLORS["secondary"], fg=COLORS["accent_dark"]).pack(side="left", padx=16, pady=12)
    tk.Label(header, text="Каталог товаров", font=(FONT, 20, "bold"), bg=COLORS["secondary"], fg=COLORS["text"]).pack(side="left")
    count_label = tk.Label(header, text="Моделей: …", font=(FONT, 11), bg=COLORS["secondary"], fg=COLORS["muted"])
    count_label.pack(side="right", padx=(0, 12))
    refresh_button = tk.Button(
        header,
        text="Обновить каталог",
        font=(FONT, 11, "bold"),
        bg=COLORS["accent"],
        fg="#FFFFFF",
        activebackground=COLORS["accent_dark"],
        activeforeground="#FFFFFF",
        relief="flat",
        bd=0,
        padx=14,
        pady=6,
        cursor="hand2",
    )
    refresh_button.pack(side="right", padx=(0, 12), pady=12)
    container = tk.Frame(root, bg=COLORS["background"])
    container.pack(fill="both", expand=True)
    canvas = tk.Canvas(container, bg=COLORS["background"], highlightthickness=0)
    scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    inner = tk.Frame(canvas, bg=COLORS["background"])
    window_id = canvas.create_window((0, 0), window=inner, anchor="nw")
    inner.bind("<Configure>", lambda event: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.bind("<Configure>", lambda event: canvas.itemconfigure(window_id, width=event.width))
    root.bind_all("<MouseWheel>", lambda event: canvas.yview_scroll(-1 if event.delta > 0 else 1, "units"))
    refresh_button.configure(command=lambda: refresh_catalog(canvas, inner, count_label))
    refresh_catalog(canvas, inner, count_label)
    root.mainloop()


if __name__ == "__main__":
    main()