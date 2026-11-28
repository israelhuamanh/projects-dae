"""Seed the e-commerce catalog with 3 tech categories and 9 products with images."""

import io
import os
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw, ImageFont

from catalog.models import Category, Product


CATEGORIES_DATA = [
    {
        "name": "Laptops & Workstations",
        "slug": "laptops-workstations",
        "description": "High-performance ultrabooks and mobile workstations for engineering and creative workflows.",
    },
    {
        "name": "Peripherals & Audio",
        "slug": "peripherals-audio",
        "description": "Mechanical keyboards, ergonomic mice, and studio-grade noise-canceling audio gear.",
    },
    {
        "name": "Monitors & Components",
        "slug": "monitors-components",
        "description": "High-refresh 4K displays, NVMe solid-state storage, and discrete graphics hardware.",
    },
]

PRODUCTS_DATA = [
    {
        "category_slug": "laptops-workstations",
        "name": "ZenBook Pro 14 OLED",
        "description": "14.5-inch 2.8K 120Hz OLED display, Intel Core Ultra 9, 32GB LPDDR5X RAM, and 1TB NVMe SSD.",
        "price": Decimal("1499.00"),
        "stock": 12,
        "filename": "zenbook_pro_14.png",
        "icon": "laptop",
        "palette": ("#0F172A", "#1E3A8A", "#38BDF8"),
        "badge": "OLED 120Hz",
    },
    {
        "category_slug": "laptops-workstations",
        "name": "ThinkPad X1 Carbon Gen 12",
        "description": "Carbon-fiber enterprise ultrabook with Intel Core Ultra 7 vPro, 32GB RAM, and MIL-STD-810H durability.",
        "price": Decimal("1749.00"),
        "stock": 8,
        "filename": "thinkpad_x1_carbon.png",
        "icon": "laptop",
        "palette": ("#111827", "#374151", "#EF4444"),
        "badge": "vPro Enterprise",
    },
    {
        "category_slug": "laptops-workstations",
        "name": "MacBook Air 15 M3",
        "description": "15.3-inch Liquid Retina display, Apple M3 8-core CPU, 16GB unified memory, and 18-hour battery life.",
        "price": Decimal("1399.00"),
        "stock": 15,
        "filename": "macbook_air_m3.png",
        "icon": "laptop",
        "palette": ("#1E293B", "#475569", "#A5B4FC"),
        "badge": "Apple M3",
    },
    {
        "category_slug": "peripherals-audio",
        "name": "Keychron Q1 Pro Mechanical Keyboard",
        "description": "CNC machined aluminum 75% wireless mechanical keyboard with hot-swappable switches and QMK/VIA support.",
        "price": Decimal("199.00"),
        "stock": 24,
        "filename": "keychron_q1_pro.png",
        "icon": "keyboard",
        "palette": ("#18181B", "#27272A", "#F97316"),
        "badge": "QMK / VIA",
    },
    {
        "category_slug": "peripherals-audio",
        "name": "Logitech MX Master 3S Wireless Mouse",
        "description": "8000 DPI Darkfield optical sensor, MagSpeed electromagnetic scroll wheel, and multi-device Flow connectivity.",
        "price": Decimal("99.90"),
        "stock": 35,
        "filename": "logitech_mx_master_3s.png",
        "icon": "mouse",
        "palette": ("#0F172A", "#334155", "#2DD4BF"),
        "badge": "8000 DPI",
    },
    {
        "category_slug": "peripherals-audio",
        "name": "Sony WH-1000XM5 Studio Headset",
        "description": "Industry-leading multi-microphone active noise cancellation, 30-hour battery, and LDAC Hi-Res Wireless audio.",
        "price": Decimal("349.00"),
        "stock": 18,
        "filename": "sony_wh1000xm5.png",
        "icon": "headset",
        "palette": ("#1C1917", "#44403C", "#F59E0B"),
        "badge": "ANC Hi-Res",
    },
    {
        "category_slug": "monitors-components",
        "name": "LG UltraGear 27 4K 144Hz Monitor",
        "description": "27-inch Nano IPS UHD 3840x2160 panel, 1ms GtG response time, HDMI 2.1, and NVIDIA G-SYNC compatibility.",
        "price": Decimal("589.00"),
        "stock": 10,
        "filename": "lg_ultragear_27_4k.png",
        "icon": "monitor",
        "palette": ("#09090B", "#312E81", "#C084FC"),
        "badge": "4K 144Hz",
    },
    {
        "category_slug": "monitors-components",
        "name": "Samsung 990 Pro 2TB NVMe SSD",
        "description": "PCIe 4.0 x4 M.2 internal solid-state drive delivering sequential read speeds up to 7,450 MB/s.",
        "price": Decimal("169.50"),
        "stock": 40,
        "filename": "samsung_990_pro_2tb.png",
        "icon": "ssd",
        "palette": ("#0C0A09", "#1E293B", "#22C55E"),
        "badge": "7450 MB/s",
    },
    {
        "category_slug": "monitors-components",
        "name": "NVIDIA GeForce RTX 4070 Super 12GB",
        "description": "Ada Lovelace architecture GPU with 12GB GDDR6X memory, DLSS 3.5 frame generation, and dual-fan cooling.",
        "price": Decimal("629.00"),
        "stock": 6,
        "filename": "rtx_4070_super.png",
        "icon": "gpu",
        "palette": ("#052E16", "#14532D", "#4ADE80"),
        "badge": "12GB GDDR6X",
    },
]


def _load_font(size: int, bold: bool = False):
    """Load a TrueType font from the system or fall back to Pillow default."""
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def _hex_to_rgb(hex_color: str):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i : i + 2], 16) for i in (0, 2, 4))


def _render_product_image(name: str, badge: str, icon: str, palette: tuple) -> bytes:
    """Render a clean, high-resolution product illustration as PNG bytes."""
    width, height = 800, 520
    bg_start = _hex_to_rgb(palette[0])
    bg_end = _hex_to_rgb(palette[1])
    accent = _hex_to_rgb(palette[2])

    img = Image.new("RGB", (width, height), bg_start)
    draw = ImageDraw.Draw(img)

    # Vertical gradient background
    for y in range(height):
        ratio = y / float(height - 1)
        r = int(bg_start[0] * (1 - ratio) + bg_end[0] * ratio)
        g = int(bg_start[1] * (1 - ratio) + bg_end[1] * ratio)
        b = int(bg_start[2] * (1 - ratio) + bg_end[2] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Subtle decorative glow circle
    draw.ellipse([230, 50, 570, 390], outline=accent, width=2)

    # Draw stylized product silhouette
    if icon == "laptop":
        draw.rounded_rectangle([240, 110, 560, 305], radius=16, fill=(15, 23, 42), outline=accent, width=4)
        draw.rounded_rectangle([258, 128, 542, 287], radius=8, fill=(30, 41, 59))
        draw.line([(280, 250), (350, 200), (430, 230), (515, 155)], fill=accent, width=5)
        draw.polygon([(200, 315), (600, 315), (625, 345), (175, 345)], fill=(203, 213, 225))
        draw.rounded_rectangle([355, 322, 445, 332], radius=4, fill=(100, 116, 139))
    elif icon == "keyboard":
        draw.rounded_rectangle([170, 150, 630, 320], radius=18, fill=(24, 24, 27), outline=accent, width=4)
        for row in range(4):
            for col in range(11):
                x0 = 195 + col * 38
                y0 = 175 + row * 32
                fill_key = accent if (row == 0 and col == 0) or (row == 3 and col == 10) else (63, 63, 70)
                draw.rounded_rectangle([x0, y0, x0 + 30, y0 + 24], radius=5, fill=fill_key)
    elif icon == "mouse":
        draw.rounded_rectangle([320, 95, 480, 355], radius=78, fill=(30, 41, 59), outline=accent, width=4)
        draw.line([(400, 98), (400, 210)], fill=accent, width=3)
        draw.rounded_rectangle([390, 135, 410, 185], radius=8, fill=accent)
    elif icon == "headset":
        draw.arc([260, 90, 540, 370], start=180, end=360, fill=accent, width=14)
        draw.rounded_rectangle([240, 210, 305, 335], radius=24, fill=(30, 41, 59), outline=accent, width=4)
        draw.rounded_rectangle([495, 210, 560, 335], radius=24, fill=(30, 41, 59), outline=accent, width=4)
    elif icon == "monitor":
        draw.rounded_rectangle([205, 95, 595, 310], radius=14, fill=(15, 23, 42), outline=accent, width=4)
        draw.rounded_rectangle([222, 112, 578, 293], radius=6, fill=(30, 27, 75))
        draw.rectangle([380, 310, 420, 355], fill=(148, 163, 184))
        draw.rounded_rectangle([320, 350, 480, 366], radius=6, fill=(203, 213, 225))
    elif icon == "ssd":
        draw.rounded_rectangle([190, 175, 610, 295], radius=12, fill=(15, 23, 42), outline=accent, width=4)
        draw.rectangle([225, 200, 320, 270], fill=(30, 41, 59), outline=accent, width=2)
        draw.rectangle([340, 200, 455, 270], fill=(30, 41, 59), outline=accent, width=2)
        for pin in range(6):
            draw.rectangle([585, 192 + pin * 15, 608, 200 + pin * 15], fill=(250, 204, 21))
    elif icon == "gpu":
        draw.rounded_rectangle([185, 145, 615, 315], radius=16, fill=(15, 23, 42), outline=accent, width=4)
        draw.ellipse([235, 170, 355, 290], fill=(20, 83, 45), outline=accent, width=4)
        draw.ellipse([445, 170, 565, 290], fill=(20, 83, 45), outline=accent, width=4)
        draw.ellipse([280, 215, 310, 245], fill=accent)
        draw.ellipse([490, 215, 520, 245], fill=accent)

    # Top-left badge pill
    badge_font = _load_font(20, bold=True)
    draw.rounded_rectangle([36, 32, 230, 74], radius=18, fill=accent)
    draw.text((54, 42), badge, fill=(15, 23, 42), font=badge_font)

    # Bottom product label bar
    title_font = _load_font(28, bold=True)
    sub_font = _load_font(18, bold=False)
    draw.rectangle([0, 405, width, height], fill=(10, 15, 28))
    draw.line([(0, 405), (width, 405)], fill=accent, width=3)
    draw.text((38, 425), name, fill=(248, 250, 252), font=title_font)
    draw.text((38, 468), "TechStore DAE — Official Hardware Catalog", fill=(148, 163, 184), font=sub_font)

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return buffer.getvalue()


class Command(BaseCommand):
    """Populate the catalog with 3 categories, 9 tech products, and a dev admin user."""

    help = "Seeds 3 technology categories and 9 products with generated PNG images."

    def handle(self, *args, **options):
        user_model = get_user_model()
        admin_username = os.environ.get("DJANGO_ADMIN_USER", "admin")
        admin_password = os.environ.get("DJANGO_ADMIN_PASSWORD", "admin123")
        if not user_model.objects.filter(username=admin_username).exists():
            user_model.objects.create_superuser(
                username=admin_username,
                email="admin@techstore.local",
                password=admin_password,
            )
            self.stdout.write(self.style.SUCCESS(f"Created superuser '{admin_username}'."))

        categories_by_slug = {}
        for cat_data in CATEGORIES_DATA:
            category, created = Category.objects.update_or_create(
                slug=cat_data["slug"],
                defaults={
                    "name": cat_data["name"],
                    "description": cat_data["description"],
                },
            )
            categories_by_slug[category.slug] = category
            action = "Created" if created else "Updated"
            self.stdout.write(f"{action} category: {category.name}")

        for prod_data in PRODUCTS_DATA:
            category = categories_by_slug[prod_data["category_slug"]]
            product, created = Product.objects.update_or_create(
                name=prod_data["name"],
                defaults={
                    "category": category,
                    "description": prod_data["description"],
                    "price": prod_data["price"],
                    "stock": prod_data["stock"],
                },
            )
            if not product.image or not os.path.exists(product.image.path):
                png_bytes = _render_product_image(
                    name=prod_data["name"],
                    badge=prod_data["badge"],
                    icon=prod_data["icon"],
                    palette=prod_data["palette"],
                )
                product.image.save(
                    prod_data["filename"],
                    ContentFile(png_bytes),
                    save=True,
                )
            action = "Created" if created else "Updated"
            self.stdout.write(f"  {action} product: {product.name} (${product.price})")

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed complete: {Category.objects.count()} categories, {Product.objects.count()} products."
            )
        )
