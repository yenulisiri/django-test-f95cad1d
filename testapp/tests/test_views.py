from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_get_endpoint(self):
        url = reverse('calculate')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0) # Initial value
        self.assertEqual(Calculator.objects.count(), 1)

    def test_post_endpoint_add(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 2.5, 'num2': 3.7}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(float(response.data['result']), 6.2)
        self.assertEqual(response.data['expression'], "2.5 + 3.7 = 6.2")
        self.assertEqual(Calculator.objects.first().result, 6.2)

    def test_post_endpoint_subtract(self):
        url = reverse('calculate')
        data = {'operation': 'subtract', 'num1': 2.0, 'num2': 7.0}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(float(response.data['result']), -5.0)
        self.assertEqual(response.data['expression'], "2.0 - 7.0 = -5.0")
        self.assertEqual(Calculator.objects.first().result, -5.0)

    def test_post_endpoint_multiply(self):
        url = reverse('calculate')
        data = {'operation': 'multiply', 'num1': -3.2, 'num2': 2.0}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(float(response.data['result']), -6.4)
        self.assertEqual(response.data['expression'], "-3.2 * 2.0 = -6.4")
        self.assertEqual(Calculator.objects.first().result, -6.4)

    def test_post_endpoint_divide(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(float(response.data['result']), 5.0)
        self.assertEqual(response.data['expression'], "10.0 / 2.0 = 5.0")
        self.assertEqual(Calculator.objects.first().result, 5.0)


    def test_post_endpoint_divide_by_zero(self):
        url = reverse('calculate')
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Cannot divide by zero.")

    def test_post_endpoint_invalid_operation(self):
        url = reverse('calculate')
        data = {'operation': 'sqrt', 'num1': 9.0, 'num2': 0.0}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Invalid operation")

    def test_post_endpoint_missing_parameters(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 2.5}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Missing parameters")

    def test_post_endpoint_invalid_number_format(self):
       url = reverse('calculate')
       data = {'operation': 'add', 'num1': 'abc', 'num2': 2.5}
       response = self.client.post(url, data)

       self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
       self.assertEqual(response.data['error'], "Invalid number format")

    def test_put_endpoint_clear(self):
        url = reverse('calculate')
        calculator = Calculator.objects.create(result=10.0)
        response = self.client.put(url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)
        self.assertEqual(Calculator.objects.first().result, 0.0)

    def test_post_endpoint_add_overflow(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 1.7976931348623157E308, 'num2': 1.0}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_500_INTERNAL_SERVER_ERROR)

    def test_post_endpoint_subtract_overflow(self):
        url = reverse('calculate')
        data = {'operation': 'subtract', 'num1': 1.7976931348623157e+308, 'num2': -1.7976931348623157e+308}
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, status.HTTP_500_INTERNAL_SERVER_ERROR)

    def test_post_endpoint_multiply_overflow(self):
       url = reverse('calculate')
       data = {'operation': 'multiply', 'num1': 1.0e308, 'num2': 2.0}
       response = self.client.post(url, data)
       self.assertEqual(response.status_code, status.HTTP_500_INTERNAL_SERVER_ERROR)

    def test_post_endpoint_add_positive_floats(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 2.5, 'num2': 3.7}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(float(response.data['result']), 6.2)

    def test_post_endpoint_add_negative_floats(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': -2.5, 'num2': -3.7}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(float(response.data['result']), -6.2)

    def test_post_endpoint_add_with_null(self):
        url = reverse('calculate')
        data = {'operation': 'add', 'num1': 2.5, 'num2': None}
        response = self.client.post(url, data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data['error'], "Invalid number format")