from django.db import migrations

def add_20_products(apps, schema_editor):
    PetEssential = apps.get_model('mynewapp', 'PetEssential')
    products = [
        # Food & Nutrition
        ('Premium Dog Kibble', 'High protein for active dogs.', 45.00, 'Food'),
        ('Whiskas Wet Food', 'Salmon in gravy for adult cats.', 12.50, 'Food'),
        ('Puppy Milk Replacer', 'Vital nutrients for newborn pups.', 25.00, 'Food'),
        ('Gourmet Bird Seed', 'Mix for Parrots and Cockatiels.', 15.00, 'Food'),
        ('Rabbit Hay Cubes', 'Fiber-rich Timothy hay.', 10.00, 'Food'),
        # Toys & Entertainment
        ('Squeaky Rubber Bone', 'Durable chew toy for dogs.', 8.99, 'Toys'),
        ('Laser Pointer', 'Interactive play for cats.', 5.50, 'Toys'),
        ('Feather Wand', 'Hand-held cat teaser toy.', 7.00, 'Toys'),
        ('Rope Tug Toy', 'Great for large breed exercise.', 12.00, 'Toys'),
        ('Treat Puzzle Ball', 'Slow feeder and mental stimulant.', 18.00, 'Toys'),
        # Grooming & Care
        ('Oatmeal Shampoo', 'Soothing for sensitive skin.', 14.00, 'Grooming'),
        ('Slicker Brush', 'Removes mats and tangles easily.', 9.50, 'Grooming'),
        ('Claw Clippers', 'Ergonomic grip for safe trimming.', 11.00, 'Grooming'),
        ('De-shedding Tool', 'Reduces shedding by up to 90%.', 22.00, 'Grooming'),
        ('Fragrant Paw Balm', 'Heals dry and cracked paws.', 13.00, 'Grooming'),
        # Beds & Accessories
        ('Orthopedic Bed', 'Memory foam for senior pets.', 55.00, 'Accessories'),
        ('Cat Scratching Post', 'Sisal-wrapped vertical post.', 35.00, 'Accessories'),
        ('Travel Crate', 'Airline approved for small pets.', 45.00, 'Accessories'),
        ('LED Dog Collar', 'High visibility for night walks.', 16.00, 'Accessories'),
        ('Hamster Silent Wheel', 'Quiet exercise for small rodents.', 14.00, 'Accessories'),
    ]
    for name, desc, price, cat in products:
        PetEssential.objects.create(name=name, description=desc, price=price, category=cat, stock=50)

class Migration(migrations.Migration):
    dependencies = [
        ('mynewapp', '0002_petessential'), # Matches your previous migration
    ]
    operations = [
        migrations.RunPython(add_20_products),
    ]