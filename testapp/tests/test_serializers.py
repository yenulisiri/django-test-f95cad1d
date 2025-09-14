from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create()

    def test_serializer_valid_data(self):
        data = {'result': 123.45}
        serializer = CalculatorSerializer(instance=self.calculator, data=data)
        self.assertTrue(serializer.is_valid())
        serializer.save()
        self.calculator.refresh_from_db()
        self.assertEqual(self.calculator.result, 123.45)

    def test_serializer_invalid_data(self):
        data = {'result': 'abc'}
        serializer = CalculatorSerializer(instance=self.calculator, data=data)
        self.assertFalse(serializer.is_valid()) # It won't be invalid because the FloatField casting. To properly test validation, the Serializer would need custom validators or the model fields themselves need validation.