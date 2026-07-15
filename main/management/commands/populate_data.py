from django.core.management.base import BaseCommand
from django.core.files import File
from django.conf import settings
import requests
import os
from tempfile import NamedTemporaryFile
from main.models import Category, Product


class Command(BaseCommand):
    help = 'Populate database with categories and products with images'

    def handle(self, *args, **kwargs):
        # Categories with image URLs
        categories_data = [
            {
                'name': 'Elektronika',
                'image_url': 'https://images.unsplash.com/photo-1498049794561-7780e7231661?w=500'
            },
            {
                'name': 'Kiyimlar',
                'image_url': 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=500'
            },
            {
                'name': 'Uy-ro\'zg\'or',
                'image_url': 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500'
            },
            {
                'name': 'Sport',
                'image_url': 'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=500'
            },
            {
                'name': 'Kitoblar',
                'image_url': 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500'
            }
        ]

        # Products with image URLs
        products_data = [
            {
                'name': 'Smartphone Pro',
                'category': 'Elektronika',
                'image_url': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500',
                'description': 'Zamonaviy smartphone bilan yuqori darajadagi texnologiyalarni his qiling.',
                'price': 2999.99,
                'quantity': 50
            },
            {
                'name': 'Laptop Gaming',
                'category': 'Elektronika',
                'image_url': 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500',
                'description': 'Kuchli protsessor va grafik kartasi bilan gaming laptop.',
                'price': 5499.99,
                'quantity': 30
            },
            {
                'name': 'Erkak Kofta',
                'category': 'Kiyimlar',
                'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=500',
                'description': 'Qulay va zamonaviy erkaklar uchun kofta.',
                'price': 89.99,
                'quantity': 100
            },
            {
                'name': 'Ayol Ko\'ylak',
                'category': 'Kiyimlar',
                'image_url': 'https://images.unsplash.com/photo-1434389677669-e08b4cac3105?w=500',
                'description': 'Chiroyli va zamonaviy ayollar ko\'ylagi.',
                'price': 129.99,
                'quantity': 80
            },
            {
                'name': 'Mikroto\'lqinli Pech',
                'category': 'Uy-ro\'zg\'or',
                'image_url': 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500',
                'description': 'Tez va samarali ovqat pishirish uchun mikroto\'lqinli pech.',
                'price': 199.99,
                'quantity': 40
            },
            {
                'name': 'Kofe Mashina',
                'category': 'Uy-ro\'zg\'or',
                'image_url': 'https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=500',
                'description': 'Uyda professional kofe tayyorlash uchun mashina.',
                'price': 349.99,
                'quantity': 25
            },
            {
                'name': 'Futbol To\'pi',
                'category': 'Sport',
                'image_url': 'https://images.unsplash.com/photo-1614632537197-38a17061c2bd?w=500',
                'description': 'Professional futbol to\'pi.',
                'price': 49.99,
                'quantity': 150
            },
            {
                'name': 'Fitnes Qo\'lqop',
                'category': 'Sport',
                'image_url': 'https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?w=500',
                'description': 'Sport mashg\'ulotlari uchun qo\'lqop.',
                'price': 29.99,
                'quantity': 200
            },
            {
                'name': 'Python Dasturlash',
                'category': 'Kitoblar',
                'image_url': 'https://images.unsplash.com/photo-1532012197267-da84d127e765?w=500',
                'description': 'Python dasturlash tilini o\'rganish uchun kitob.',
                'price': 39.99,
                'quantity': 60
            },
            {
                'name': 'Biznes Strategiyasi',
                'category': 'Kitoblar',
                'image_url': 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=500',
                'description': 'Muvaffaqiyatli biznes strategiyalari haqida kitob.',
                'price': 44.99,
                'quantity': 45
            }
        ]

        # Create categories
        self.stdout.write('Creating categories...')
        category_map = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                name=cat_data['name']
            )
            if created or not category.image:
                image = self.download_image(cat_data['image_url'])
                if image:
                    category.image.save(
                        f"{cat_data['name'].lower()}.jpg",
                        image,
                        save=True
                    )
            category_map[cat_data['name']] = category
            self.stdout.write(f'  - {cat_data["name"]}')

        # Create products
        self.stdout.write('Creating products...')
        for prod_data in products_data:
            category = category_map.get(prod_data['category'])
            if category:
                product, created = Product.objects.get_or_create(
                    name=prod_data['name'],
                    category=category,
                    defaults={
                        'description': prod_data['description'],
                        'price': prod_data['price'],
                        'quantitiy': prod_data['quantity']
                    }
                )
                if created or not product.image:
                    image = self.download_image(prod_data['image_url'])
                    if image:
                        product.image.save(
                            f"{prod_data['name'].lower().replace(' ', '_')}.jpg",
                            image,
                            save=True
                        )
                self.stdout.write(f'  - {prod_data["name"]}')

        self.stdout.write(self.style.SUCCESS('Data populated successfully!'))

    def download_image(self, url):
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                img_temp = NamedTemporaryFile(delete=True)
                img_temp.write(response.content)
                img_temp.flush()
                return File(img_temp)
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Failed to download image from {url}: {e}'))
        return None
