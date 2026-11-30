from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from .models import Menu, Booking
from .serializers import MenuSerializer

class MenuItemTest(TestCase):
    def test_get_item(self):
        item = Menu.objects.create(name="IceCream", price=80, menu_item_description="Vanilla scoop")
        self.assertEqual(str(item), "IceCream : 80")

class MenuViewTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        Menu.objects.create(name="Greek Salad", price=12, menu_item_description="Fresh feta and olives")
        Menu.objects.create(name="Bruschetta", price=10, menu_item_description="Grilled bread with tomatoes")

    def test_getall(self):
        response = self.client.get('/api/menu-items/')
        menus = Menu.objects.all()
        serializer = MenuSerializer(menus, many=True)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, serializer.data)
