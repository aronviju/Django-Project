from django.test import TestCase
from django.urls import reverse
from .models import Mobile


class MobileCRUDTests(TestCase):

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Mobile Shop Inventory System')

    def test_create_mobile(self):
        response = self.client.post(reverse('add_mobile'), {
            'model_name': 'Galaxy S24', 'brand': 'Samsung',
            'colour': 'Black', 'price': '79999',
        })
        self.assertRedirects(response, reverse('mobile_list'))
        self.assertEqual(Mobile.objects.count(), 1)

    def test_empty_field_not_saved(self):
        self.client.post(reverse('add_mobile'), {
            'model_name': '', 'brand': 'Samsung',
            'colour': 'Black', 'price': '79999',
        })
        self.assertEqual(Mobile.objects.count(), 0)

    def test_read_mobiles(self):
        Mobile.objects.create(model_name='iPhone 15', brand='Apple', colour='Blue', price='69999')
        response = self.client.get(reverse('mobile_list'))
        self.assertContains(response, 'iPhone 15')

    def test_update_mobile(self):
        mobile = Mobile.objects.create(model_name='Pixel 8', brand='Google', colour='White', price='59999')
        response = self.client.post(reverse('edit_mobile', args=[mobile.id]), {
            'model_name': 'Pixel 8 Pro', 'brand': 'Google',
            'colour': 'White', 'price': '89999',
        })
        self.assertRedirects(response, reverse('mobile_list'))
        mobile.refresh_from_db()
        self.assertEqual(mobile.model_name, 'Pixel 8 Pro')

    def test_delete_mobile(self):
        mobile = Mobile.objects.create(model_name='Nord 3', brand='OnePlus', colour='Grey', price='29999')
        response = self.client.post(reverse('delete_mobile', args=[mobile.id]))
        self.assertRedirects(response, reverse('mobile_list'))
        self.assertEqual(Mobile.objects.count(), 0)
