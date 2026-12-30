from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Category, Product, Tag


class ProductListViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.lighting = Category.objects.create(name='Lighting')
        cls.wiring = Category.objects.create(name='Wiring')

        cls.led = Tag.objects.create(name='led')
        cls.outdoor = Tag.objects.create(name='outdoor')
        cls.sale = Tag.objects.create(name='sale')

        cls.bulb = Product.objects.create(
            name='LED Bulb', sku='EL-001', price=Decimal('9.99'),
            description='Energy saving waterproof bulb',
            category=cls.lighting,
        )
        cls.bulb.tags.add(cls.led, cls.outdoor)

        cls.lamp = Product.objects.create(
            name='Desk Lamp', sku='EL-002', price=Decimal('29.99'),
            description='Adjustable desk lamp',
            category=cls.lighting,
        )
        cls.lamp.tags.add(cls.led)

        cls.cable = Product.objects.create(
            name='Extension Cable', sku='EL-003', price=Decimal('14.99'),
            description='Waterproof outdoor extension cable',
            category=cls.wiring,
        )
        cls.cable.tags.add(cls.outdoor, cls.sale)

    def get_products(self, params=None):
        response = self.client.get(reverse('catalog:product_list'), params or {})
        self.assertEqual(response.status_code, 200)
        return response.context['page_obj'].object_list

    def test_no_filters_returns_all_products(self):
        self.assertEqual(len(self.get_products()), 3)

    def test_search_description_case_insensitive(self):
        products = self.get_products({'prod_desc': 'WATERPROOF'})
        self.assertEqual({p.sku for p in products}, {'EL-001', 'EL-003'})

    def test_filter_by_category(self):
        products = self.get_products({'category': self.lighting.id})
        self.assertEqual({p.sku for p in products}, {'EL-001', 'EL-002'})

    def test_filter_by_single_tag(self):
        products = self.get_products({'tags': [self.led.id]})
        self.assertEqual({p.sku for p in products}, {'EL-001', 'EL-002'})

    def test_multiple_tags_match_any_without_duplicates(self):
        # Bulb has both led and outdoor; it must appear only once.
        products = self.get_products({'tags': [self.led.id, self.outdoor.id]})
        skus = [p.sku for p in products]
        self.assertEqual(sorted(skus), ['EL-001', 'EL-002', 'EL-003'])
        self.assertEqual(len(skus), len(set(skus)))

    def test_combined_filters_narrow_results(self):
        products = self.get_products({
            'prod_desc': 'waterproof',
            'category': self.wiring.id,
            'tags': [self.sale.id],
        })
        self.assertEqual([p.sku for p in products], ['EL-003'])

    def test_no_match_returns_empty(self):
        products = self.get_products({'prod_desc': 'nonexistent'})
        self.assertEqual(len(products), 0)
