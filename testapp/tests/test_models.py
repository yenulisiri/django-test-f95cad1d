from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculator = Calculator.objects.create()
        self.assertIsInstance(calculator, Calculator)
        self.assertEqual(calculator.result, 0.0)

    def test_model_methods(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.add(2.5, 3.7), 6.2)
        self.assertEqual(calculator.subtract(10.5, 5.2), 5.3)
        self.assertEqual(calculator.multiply(-3.2, 2.0), -6.4)

        with self.assertRaises(ValueError) as context:
            calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

        calculator.result = 10.0
        self.assertEqual(calculator.get_result(), 10.0)

        calculator.clear()
        self.assertEqual(calculator.result, 0.0)