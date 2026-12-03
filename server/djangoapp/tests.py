import json
from unittest.mock import patch
from django.test import TestCase, override_settings
from .models import CarMake, CarModel

@override_settings(ALLOWED_HOSTS=['testserver'])
class ApplicationTests(TestCase):
    def test_static_pages(self):
        self.assertContains(self.client.get('/about'), 'About Best Cars')
        self.assertContains(self.client.get('/contact'), 'Contact Us')

    def test_registration_login_and_logout(self):
        body = json.dumps({'userName': 'demo', 'password': 'testing-123', 'firstName': 'Demo', 'lastName': 'User'})
        self.assertEqual(self.client.post('/djangoapp/registration', body, content_type='application/json').json()['status'], 'Authenticated')
        self.assertEqual(self.client.get('/djangoapp/logout').json()['status'], 'Logged out')
        response = self.client.post('/djangoapp/login', body, content_type='application/json')
        self.assertEqual(response.json()['status'], 'Authenticated')
        self.assertEqual(self.client.post('/djangoapp/registration', body, content_type='application/json').status_code, 409)

    def test_car_models(self):
        make = CarMake.objects.create(name='Example')
        CarModel.objects.create(car_make=make, name='One', type='Sedan', year=2020)
        self.assertEqual(self.client.get('/djangoapp/get_cars').json()['CarModels'][0]['CarMake'], 'Example')

    @patch('djangoapp.restapis.get_request', return_value=[{'id': 1, 'state': 'Kansas'}])
    def test_dealer_proxy(self, mocked):
        response = self.client.get('/djangoapp/get_dealers/Kansas')
        self.assertEqual(response.json()['dealers'][0]['state'], 'Kansas')
        mocked.assert_called_once_with('fetchDealers/Kansas')

