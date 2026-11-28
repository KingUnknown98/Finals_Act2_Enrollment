from rest_framework import status
from rest_framework.test import APITestCase


class ProductApiTests(APITestCase):
    def test_list_returns_at_least_twenty_seeded_products(self):
        response = self.client.get('/api/products/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 20)
        self.assertIn('sku', response.data[0])
        self.assertEqual(
            {product['category'] for product in response.data},
            {'Electronics'},
        )

    def test_product_detail_returns_product(self):
        product_id = self.client.get('/api/products/').data[0]['id']
        response = self.client.get(f'/api/products/{product_id}/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('name', response.data)

    def test_products_can_be_searched(self):
        response = self.client.get('/api/products/?search=headphones')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue(response.data)
        self.assertTrue(
            all('headphones' in product['name'].lower() for product in response.data)
        )
