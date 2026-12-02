from rest_framework import status
from rest_framework.test import APITestCase

from .models import Product


class ProductApiTests(APITestCase):
    def test_create_and_list_products(self):
        payload = {
            "name": "Teclado",
            "price": "89.90",
            "stock": 12,
            "category": "Perifericos",
        }

        create_response = self.client.post(
            "/api/products/",
            payload,
            format="json",
        )

        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 1)

        list_response = self.client.get("/api/products/")

        self.assertEqual(list_response.status_code, status.HTTP_200_OK)
        self.assertEqual(list_response.data["count"], 1)
        self.assertEqual(list_response.data["results"][0]["name"], "Teclado")

    def test_rejects_negative_price(self):
        response = self.client.post(
            "/api/products/",
            {
                "name": "Producto invalido",
                "price": "-1.00",
                "stock": 1,
                "category": "Pruebas",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Product.objects.count(), 0)
