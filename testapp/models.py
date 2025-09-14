from django.db import models
from django.contrib.auth.models import User

class Calculator(models.Model):
    result = models.FloatField(default=0.0)

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

    def get_result(self):
        return self.result

    def clear(self):
        self.result = 0.0