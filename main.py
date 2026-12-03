# Тренировочная версия модуля 2: данные в списке вместо базы данных.
import tkinter as tk
from datetime import date, timedelta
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


def was_ordered_last_month(last_order_date, today):
    """Заказ попадал в предыдущий календарный месяц относительно today?"""
    if last_order_date is None:
        return False
    month_start = today.replace(day=1)
    prev_start = (month_start - timedelta(days=1)).replace(day=1)
    return prev_start <= last_order_date < month_start


def price_with_discount(price, ordered_last_month):
    if ordered_last_month:
        return price
    return round(price * 0.75, 2)


def load_catalog():
    # Временные данные. Позже заменим это тело на SELECT из PostgreSQL.
    today = date.today()
    prev_month_day = today.replace(day=1) - timedelta(days=10)
    old_order_day = today.replace(day=1) - timedelta(days=40)
    return [
        {"name": "Runner", "category": "Кроссовки", "manufacturer": "Kappa", "composition": "Текстиль", "price": 3499.0, "image": "1.jpg", "sizes": {41: 8, 42: 12, 43: 6}, "last_order_date": prev_month_day},
        {"name": "Chelsea", "category": "Ботинки", "manufacturer": "Alessio Nesca", "composition": "Натуральная кожа", "price": 5999.0, "image": "2.jpg", "sizes": {36: 5, 37: 7, 38: 4}, "last_order_date": prev_month_day},
        {"name": "Street", "category": "Кеды", "manufacturer": "Crosby", "composition": "Текстиль", "price": 2199.0, "image": "4.jpg", "sizes": {36: 1, 37: 1}, "last_order_date": old_order_day},
        {"name": "Comfort", "category": "Полуботинки", "manufacturer": "Tervolina", "composition": "Натуральная кожа", "price": 5299.0, "image": None, "sizes": {42: 1}, "last_order_date": None},
        {"name": "Winter", "category": "Сапоги", "manufacturer": "Vitacci", "composition": "Натуральная кожа", "price": 7899.0, "image": "5.jpg", "sizes": {36: 4, 37: 6, 38: 5, 39: 3}, "last_order_date": old_order_day},
        {"name": "Light", "category": "Кроссовки", "manufacturer": "Kappa", "composition": "Текстиль", "price": 3199.0, "image": "8.jpg", "sizes": {}, "last_order_date": prev_month_day},
    ]


def load_photo(image_name, size=(110, 110)):
    path = None
    if image_name:
        candidate = IMAGES_DIR / image_name
        if candidate.is_file():
            path = candidate
    if path is None:
        placeholder = RESOURCES_DIR / "picture.png"
        if placeholder.is_file():
            path = placeholder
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
    return f"{value:.2f}".replace(".", ",") + " ₽"


def build_card(parent, product):
    total_pairs = sum(product["sizes"].values())
    ordered = was_ordered_last_month(product["last_order_date"], date.today())
    final_price = price_with_discount(product["price"], ordered)
    low_stock = total_pairs <= 3
    bg = COLORS["highlight"] if low_stock else COLORS["background"]
    text_color = COLORS["text_on_highlight"] if low_stock else COLORS["text"]
    muted_color = COLORS["text_on_highlight"] if low_stock else COLORS["muted"]
    card = tk.Frame(parent, bg=bg, highlightbackground=COLORS["border"], highlightthickness=1, padx=12, pady=10)
    card.columnconfigure(1, weight=1)
    photo = load_photo(product["image"])
    image_label = tk.Label(card, image=photo, bg=bg)
    image_label.image = photo
    image_label.grid(row=0, column=0, sticky="n", padx=(0, 14))
    info = tk.Frame(card, bg=bg)
    info.grid(row=0, column=1, sticky="w")
    tk.Label(info, text=product["category"], font=(FONT, 11, "bold"), bg=bg, fg=muted_color).pack(anchor="w")
    tk.Label(info, text=product["name"], font=(FONT, 16, "bold"), bg=bg, fg=text_color).pack(anchor="w")
    tk.Label(info, text=f"Производство: {product['manufacturer']}", font=(FONT, 12), bg=bg, fg=text_color).pack(anchor="w")
    tk.Label(info, text=f"Состав: {product['composition']}", font=(FONT, 12), bg=bg, fg=text_color).pack(anchor="w")
    tk.Label(info, text=f"Количество пар: {total_pairs}", font=(FONT, 12, "bold"), bg=bg, fg=text_color).pack(anchor="w", pady=(4, 0))
    price_frame = tk.Frame(card, bg=bg)
    price_frame.grid(row=0, column=2, sticky="e", padx=(14, 0))
    if ordered:
        tk.Label(price_frame, text=format_price(product["price"]), font=(FONT, 17, "bold"), bg=bg, fg=text_color).pack(anchor="e")
    else:
        tk.Label(price_frame, text=format_price(product["price"]), font=(FONT, 12, "overstrike"), bg=bg, fg=muted_color).pack(anchor="e")
        tk.Label(price_frame, text=format_price(final_price), font=(FONT, 17, "bold"), bg=bg, fg=text_color).pack(anchor="e")
        tk.Label(price_frame, text="Скидка 25%", font=(FONT, 10, "bold"), bg=COLORS["accent"], fg="#FFFFFF", padx=6).pack(anchor="e", pady=(4, 0))
    return card


def main():
    root = tk.Tk()
    root.title("Чудо Обувь — Каталог товаров")
    root.geometry("980x680")
    root.configure(bg=COLORS["background"])
    icon_path = RESOURCES_DIR / "Чудо Обувь.ico"
    if icon_path.is_file():
        try:
            root.iconbitmap(str(icon_path))
        except tk.TclError:
            pass
    header = tk.Frame(root, bg=COLORS["secondary"])
    header.pack(fill="x")
    logo_path = RESOURCES_DIR / "Чудо Обувь.png"
    if logo_path.is_file():
        logo_image = Image.open(logo_path)
        logo_image.thumbnail((300, 56))
        logo_photo = ImageTk.PhotoImage(logo_image)
        logo_label = tk.Label(header, image=logo_photo, bg=COLORS["secondary"])
        logo_label.image = logo_photo
        logo_label.pack(side="left", padx=(16, 12), pady=12)
    else:
        tk.Label(header, text="Чудо Обувь", font=(FONT, 18, "bold"), bg=COLORS["secondary"], fg=COLORS["accent_dark"]).pack(side="left", padx=16, pady=12)
    tk.Label(header, text="Каталог товаров", font=(FONT, 20, "bold"), bg=COLORS["secondary"], fg=COLORS["text"]).pack(side="left")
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
    for product in load_catalog():
        card = build_card(inner, product)
        card.pack(fill="x", padx=14, pady=6)
    root.mainloop()


if __name__ == "__main__":
    main()