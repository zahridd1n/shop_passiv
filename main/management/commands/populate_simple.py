from django.core.management.base import BaseCommand
from django.core.files import File
from main.models import Category, Product
import requests
from tempfile import NamedTemporaryFile


class Command(BaseCommand):
    help = 'Populate database with categories and products'

    def handle(self, *args, **kwargs):
        # Categories
        categories = [
            ('Elektronika', 'https://images.unsplash.com/photo-1498049794561-7780e7231661?w=500'),
            ('Kiyimlar', 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=500'),
            ('Uy-ro\'zg\'or', 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500'),
            ('Sport', 'https://images.unsplash.com/photo-1517836357463-d25dfeac3438?w=500'),
            ('Kitoblar', 'https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500')
        ]

        # Products
        products = [
            ('Smartphone Pro', 'Elektronika', 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=500', 'Zamonaviy smartphone', 2999.99, 50),
            ('Laptop Gaming', 'Elektronika', 'https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=500', 'Kuchli gaming laptop', 5499.99, 30),
            ('Erkak Kofta', 'Kiyimlar', 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=500', 'Qulay erkak kofta', 89.99, 100),
            ('Ayol Ko\'ylak', 'Kiyimlar', 'https://images.unsplash.com/photo-1434389677669-e08b4cac3105?w=500', 'Chiroyli ayol ko\'ylak', 129.99, 80),
            ('Mikroto\'lqinli Pech', 'Uy-ro\'zg\'or', 'https://images.unsplash.com/photo-1556909114-f6e7ad7d3136?w=500', 'Tez pishirish uchun', 199.99, 40),
            ('Kofe Mashina', 'Uy-ro\'zg\'or', 'https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=500', 'Professional kofe mashina', 349.99, 25),
            ('Futbol To\'pi', 'Sport', 'https://images.unsplash.com/photo-1614632537197-38a17061c2bd?w=500', 'Professional futbol to\'pi', 49.99, 150),
            ('Fitnes Qo\'lqop', 'Sport', 'https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?w=500', 'Sport qo\'lqop', 29.99, 200),
            ('Python Dasturlash', 'Kitoblar', 'https://images.unsplash.com/photo-1532012197267-da84d127e765?w=500', 'Python o\'rganish kitobi', 39.99, 60),
            ('Biznes Strategiyasi', 'Kitoblar', 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=500', 'Biznes strategiyasi kitobi', 44.99, 45)
        ]

        cat_map = {}
        for name, url in categories:
            cat, created = Category.objects.get_or_create(name=name)
            if created or not cat.image:
                img = self.download_image(url)
                if img:
                    cat.image.save(f"{name.lower()}.jpg", img, save=True)
            cat_map[name] = cat
            self.stdout.write(f'Category: {name}')

        for name, cat_name, url, desc, price, qty in products:
            cat = cat_map.get(cat_name)
            if cat:
                prod, created = Product.objects.get_or_create(
                    name=name, category=cat,
                    defaults={'description': desc, 'price': price, 'quantitiy': qty}
                )
                if created or not prod.image:
                    img = self.download_image(url)
                    if img:
                        prod.image.save(f"{name.lower().replace(' ', '_')}.jpg", img, save=True)
                self.stdout.write(f'Product: {name}')

        self.stdout.write('Done!')

    def download_image(self, url):
        try:
            r = requests.get(url, timeout=10)
            if r.status_code == 200:
                tmp = NamedTemporaryFile(delete=True)
                tmp.write(r.content)
                tmp.flush()
                return File(tmp)
        except:
            pass
        return None
