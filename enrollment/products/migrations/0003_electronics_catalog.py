from decimal import Decimal

from django.db import migrations


PRODUCTS = [
    ('EL-001', 'EL-001', 'Wireless Headphones', 'Over-ear headphones with active noise cancellation and 30-hour battery life.', 'Electronics', '79.99', 24, 'Wireless Headphones', 'Over-ear headphones with active noise cancellation and 30-hour battery life.', '79.99', 24),
    ('EL-002', 'EL-002', 'Bluetooth Speaker', 'Portable waterproof speaker with clear stereo sound.', 'Electronics', '49.50', 35, 'Bluetooth Speaker', 'Portable waterproof speaker with clear stereo sound.', '49.50', 35),
    ('EL-003', 'EL-003', 'Smart Watch', 'Fitness and notification tracking with a bright touch display.', 'Electronics', '129.00', 18, 'Smart Watch', 'Fitness and notification tracking with a bright touch display.', '129.00', 18),
    ('EL-004', 'EL-004', 'USB-C Charger', 'Compact 30-watt fast charger for phones and tablets.', 'Electronics', '19.99', 60, 'USB-C Charger', 'Compact 30-watt fast charger for phones and tablets.', '19.99', 60),
    ('EL-005', 'EL-005', 'Mechanical Keyboard', 'Tenkeyless keyboard with tactile switches and white backlighting.', 'Electronics', '89.00', 14, 'Mechanical Keyboard', 'Tenkeyless keyboard with tactile switches and white backlighting.', '89.00', 14),
    ('EL-006', 'EL-006', 'Wireless Mouse', 'Ergonomic wireless mouse with adjustable sensitivity.', 'Electronics', '27.95', 42, 'Wireless Mouse', 'Ergonomic wireless mouse with adjustable sensitivity.', '27.95', 42),
    ('EL-007', 'EL-007', '4K Monitor', '27-inch UHD monitor with adjustable stand and HDMI input.', 'Electronics', '299.99', 8, '4K Monitor', '27-inch UHD monitor with adjustable stand and HDMI input.', '299.99', 8),
    ('EL-008', 'EL-008', 'HD Webcam', '1080p webcam with stereo microphones for video calls.', 'Electronics', '54.00', 21, 'HD Webcam', '1080p webcam with stereo microphones for video calls.', '54.00', 21),
    ('HM-001', 'EL-009', 'Ceramic Coffee Mug', 'Dishwasher-safe stoneware mug with a comfortable handle.', 'Home', '12.50', 50, 'Portable SSD', 'Compact 1 TB solid-state drive with a fast USB-C connection.', '99.00', 17),
    ('HM-002', 'EL-010', 'Stainless Water Bottle', 'Insulated 750 ml bottle that keeps drinks cold for hours.', 'Home', '24.00', 33, 'Wi-Fi 6 Router', 'Dual-band wireless router with gigabit Ethernet ports.', '119.99', 10),
    ('HM-003', 'EL-011', 'Adjustable Desk Lamp', 'LED desk lamp with three brightness levels and a flexible arm.', 'Home', '35.99', 16, 'Gaming Controller', 'Wireless game controller with vibration feedback and USB-C charging.', '59.99', 22),
    ('HM-004', 'EL-012', 'Everyday Backpack', 'Lightweight 20-liter backpack with a padded laptop sleeve.', 'Accessories', '59.00', 20, '10-inch Tablet', 'Portable touchscreen tablet with 128 GB of storage.', '249.00', 13),
    ('HM-005', 'EL-013', 'Notebook Set', 'Set of three lined notebooks with durable soft covers.', 'Stationery', '14.25', 75, '20,000 mAh Power Bank', 'High-capacity portable battery with USB-C fast charging.', '44.95', 28),
    ('AP-001', 'EL-014', 'Cotton T-Shirt', 'Classic-fit cotton T-shirt for everyday wear.', 'Apparel', '18.00', 40, 'USB-C Hub', 'Seven-port hub with HDMI, USB-A, and USB-C connections.', '39.99', 31),
    ('AP-002', 'EL-015', 'Running Shoes', 'Breathable running shoes with cushioned everyday support.', 'Apparel', '74.95', 12, 'Wireless Earbuds', 'True wireless earbuds with a pocket-sized charging case.', '69.00', 19),
    ('AP-003', 'EL-016', 'Polarized Sunglasses', 'Lightweight sunglasses with UV400 polarized lenses.', 'Accessories', '32.00', 27, 'Digital Camera', 'Compact 24-megapixel camera with optical image stabilization.', '399.00', 7),
    ('SP-001', 'EL-017', 'Non-Slip Yoga Mat', 'Textured exercise mat with a carrying strap.', 'Sports', '29.99', 19, 'Smart LED Bulb', 'Dimmable color LED bulb controllable over Wi-Fi.', '16.99', 45),
    ('HM-006', 'EL-018', 'Compact Travel Umbrella', 'Wind-resistant folding umbrella with automatic open and close.', 'Accessories', '21.50', 31, 'E-reader', 'Lightweight e-reader with a glare-free display and adjustable light.', '139.00', 15),
    ('HM-007', 'EL-019', 'Soft Throw Blanket', 'Machine-washable woven blanket for a sofa or bed.', 'Home', '39.99', 11, 'Mini Projector', 'Portable 1080p projector with HDMI and built-in speakers.', '229.00', 9),
    ('HM-008', 'EL-020', 'Reusable Tote Bag', 'Foldable canvas tote bag with reinforced handles.', 'Accessories', '9.95', 90, 'Fitness Tracker', 'Water-resistant activity tracker with heart-rate monitoring.', '49.99', 26),
]


def update_products(apps, schema_editor, forward):
    product_model = apps.get_model('products', 'Product')
    database = schema_editor.connection.alias

    for product in PRODUCTS:
        old_sku, new_sku = product[:2]
        old_name, old_description, old_category, old_price, old_stock = product[2:7]
        new_name, new_description, new_price, new_stock = product[7:]
        source_sku = old_sku if forward else new_sku
        product_instance = product_model.objects.using(database).get(sku=source_sku)
        if forward:
            product_instance.sku = new_sku
            product_instance.name = new_name
            product_instance.description = new_description
            product_instance.category = 'Electronics'
            product_instance.price = Decimal(new_price)
            product_instance.stock = new_stock
        else:
            product_instance.sku = old_sku
            product_instance.name = old_name
            product_instance.description = old_description
            product_instance.category = old_category
            product_instance.price = Decimal(old_price)
            product_instance.stock = old_stock
        product_instance.save(using=database)


def use_electronics_catalog(apps, schema_editor):
    update_products(apps, schema_editor, forward=True)


def restore_previous_catalog(apps, schema_editor):
    update_products(apps, schema_editor, forward=False)


class Migration(migrations.Migration):
    dependencies = [
        ('products', '0002_seed_products'),
    ]

    operations = [
        migrations.RunPython(use_electronics_catalog, restore_previous_catalog),
    ]
