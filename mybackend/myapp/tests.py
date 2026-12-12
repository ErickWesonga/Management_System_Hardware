from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from .models import MATERIAL_CATALOG, Order, OrderItem

User = get_user_model()


class OrderApiTests(APITestCase):
    def setUp(self):
        self.customer = User.objects.create_user(
            username="customer@example.com",
            email="customer@example.com",
            password="SecurePass123!",
            first_name="Test Customer",
        )
        self.other_customer = User.objects.create_user(
            username="other@example.com",
            email="other@example.com",
            password="SecurePass123!",
            first_name="Other Customer",
        )

    def test_customer_can_place_and_only_see_their_orders(self):
        self.client.force_authenticate(user=self.customer)
        response = self.client.post(
            "/api/orders/",
            {
                "items": [
                    {"material": "Cement", "quantity": 12},
                    {"material": "sheets_corrugated_28", "quantity": 8},
                ]
            },
            format="json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["customer_email"], self.customer.email)
        self.assertEqual(len(response.data["items"]), 2)

        Order.objects.create(customer=self.other_customer)
        orders_response = self.client.get("/api/orders/")

        self.assertEqual(orders_response.status_code, 200)
        self.assertEqual(len(orders_response.data), 1)
        self.assertEqual(orders_response.data[0]["id"], response.data["id"])

    def test_order_rejects_empty_duplicate_or_nonpositive_items(self):
        self.client.force_authenticate(user=self.customer)
        invalid_orders = [
            {"items": []},
            {"items": [{"material": "Cement", "quantity": 0}]},
            {"items": [{"material": "not-a-material", "quantity": 1}]},
            {
                "items": [
                    {"material": "Cement", "quantity": 1},
                    {"material": "Cement", "quantity": 2},
                ]
            },
        ]

        for payload in invalid_orders:
            with self.subTest(payload=payload):
                response = self.client.post("/api/orders/", payload, format="json")
                self.assertEqual(response.status_code, 400)
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(OrderItem.objects.count(), 0)

    def test_staff_can_view_all_orders(self):
        staff = User.objects.create_user(
            username="admin@example.com",
            email="admin@example.com",
            password="SecurePass123!",
            is_staff=True,
        )
        Order.objects.create(customer=self.customer)
        Order.objects.create(customer=self.other_customer)
        self.client.force_authenticate(user=staff)

        response = self.client.get("/api/orders/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)

    def test_public_material_catalog_includes_product_varieties(self):
        response = self.client.get("/api/materials/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), len(MATERIAL_CATALOG))
        self.assertGreater(len(response.data), 2)
        self.assertTrue(any(item["variety"] == "Simba 32.5N - 50 kg bag" for item in response.data))


class CustomerAuthApiTests(APITestCase):
    def test_registration_creates_a_session_after_csrf_check(self):
        client = self.client_class(enforce_csrf_checks=True)
        csrf_response = client.get("/api/csrf/")
        csrf_token = csrf_response.json()["csrfToken"]

        response = client.post(
            "/api/auth/register/",
            {
                "name": "New Customer",
                "email": "new@example.com",
                "password": "AnotherSecure123!",
            },
            format="json",
            HTTP_X_CSRFTOKEN=csrf_token,
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(client.get("/api/auth/me/").json()["user"]["email"], "new@example.com")
