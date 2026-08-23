from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator
from django.db import models


class User(AbstractUser):
    """Custom user model so auth can be extended without a later migration."""

    class Meta:
        verbose_name = 'user'
        verbose_name_plural = 'users'


class Expense(models.Model):
    """A single spending record belonging to one user."""

    class Category(models.TextChoices):
        FOOD = 'Food', 'Food'
        TRANSPORT = 'Transport', 'Transport'
        SHOPPING = 'Shopping', 'Shopping'
        BILLS = 'Bills', 'Bills'
        ENTERTAINMENT = 'Entertainment', 'Entertainment'
        HEALTH = 'Health', 'Health'
        OTHER = 'Other', 'Other'

    title = models.CharField(max_length=200)
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0.01)],
    )
    category = models.CharField(max_length=32, choices=Category.choices)
    date = models.DateField()
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='expenses',
    )

    class Meta:
        ordering = ['-date', '-id']

    def __str__(self):
        return f'{self.title} ({self.amount})'
