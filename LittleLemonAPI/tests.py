from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from LittleLemonAPI.models import MenuItem, Category, Booking
from django.urls import reverse
from rest_framework import status

class BasicApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user('tester', 'test@example.com', 'testpass')
        # create category & menu item (if your models differ, adapt)
        cat = Category.objects.create(name='TestCat')
        MenuItem.objects.create(name='TestItem', price='9.99', description='t', category=cat)

    def test_get_menu_items(self):
        url = '/api/menu-items/'
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)

    def test_bookings_by_date_empty(self):
        url = '/api/bookings/?date=2099-01-01'
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
