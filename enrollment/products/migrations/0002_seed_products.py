from decimal import Decimal

from django.db import migrations


PRODUCTS = [
    ('EL-001', 'Wireless Headphones', 'Over-ear headphones with active noise cancellation and 30-hour battery life.', 'Electronics', '79.99', 24),
    ('EL-002', 'Bluetooth Speaker', 'Portable waterproof speaker with clear stereo sound.', 'Electronics', '49.50', 35),
    ('EL-003', 'Smart Watch', 'Fitness and notification tracking with a bright touch display.', 'Electronics', '129.00', 18),
    ('EL-004', 'USB-C Charger', 'Compact 30-watt fast charger for phones and tablets.', 'Electronics', '19.99', 60),
    ('EL-005', 'Mechanical Keyboard', 'Tenkeyless keyboard with tactile switches and white backlighting.', 'Electronics', '89.00', 14),
    ('EL-006', 'Wireless Mouse', 'Ergonomic wireless mouse with adjustable sensitivity.', 'Electronics', '27.95', 42),
    ('EL-007', '4K Monitor', '27-inch UHD monitor with adjustable stand and HDMI input.', 'Electronics', '299.99', 8),
    ('EL-008', 'HD Webcam', '1080p webcam with stereo microphones for video calls.', 'Electronics', '54.00', 21),
    ('HM-001', 'Ceramic Coffee Mug', 'Dishwasher-safe stoneware mug with a comfortable handle.', 'Home', '12.50', 50),
    ('HM-002', 'Stainless Water Bottle', 'Insulated 750 ml bottle that keeps drinks cold for hours.', 'Home', '24.00', 33),
    ('HM-003', 'Adjustable Desk Lamp', 'LED desk lamp with three brightness levels and a flexible arm.', 'Home', '35.99', 16),
    ('HM-004', 'Everyday Backpack', 'Lightweight 20-liter backpack with a padded laptop sleeve.', 'Accessories', '59.00', 20),
    ('HM-005', 'Notebook Set', 'Set of three lined notebooks with durable soft covers.', 'Stationery', '14.25', 75),
    ('AP-001', 'Cotton T-Shirt', 'Classic-fit cotton T-shirt for everyday wear.', 'Apparel', '18.00', 40),
    ('AP-002', 'Running Shoes', 'Breathable running shoes with cushioned everyday support.', 'Apparel', '74.95', 12),
    ('AP-003', 'Polarized Sunglasses', 'Lightweight sunglasses with UV400 polarized lenses.', 'Accessories', '32.00', 27),
    ('SP-001', 'Non-Slip Yoga Mat', 'Textured exercise mat with a carrying strap.', 'Sports', '29.99', 19),
    ('HM-006', 'Compact Travel Umbrella', 'Wind-resistant folding umbrella with automatic open and close.', 'Accessories', '21.50', 31),
    ('HM-007', 'Soft Throw Blanket', 'Machine-washable woven blanket for a sofa or bed.', 'Home', '39.99', 11),
    ('HM-008', 'Reusable Tote Bag', 'Foldable canvas tote bag with reinforced handles.', 'Accessories', '9.95', 90),
]


def seed_products(apps, schema_editor):
    product_model = apps.get_model('products', 'Product')
    database = schema_editor.connection.alias
    product_model.objects.using(database).bulk_create([
        product_model(
            sku=sku,
            name=name,
            description=description,
            category=category,
            price=Decimal(price),
            stock=stock,
        )
        for sku, name, description, category, price, stock in PRODUCTS
    ])


def remove_seeded_products(apps, schema_editor):
    product_model = apps.get_model('products', 'Product')
    database = schema_editor.connection.alias
    product_model.objects.using(database).filter(
        sku__in=[product[0] for product in PRODUCTS]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_products, remove_seeded_products),
    ]
