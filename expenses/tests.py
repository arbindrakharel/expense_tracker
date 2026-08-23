from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Expense

User = get_user_model()


class ExpenseAppTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='alice', password='pass12345')
        self.other = User.objects.create_user(username='bob', password='pass12345')
        self.expense = Expense.objects.create(
            title='Lunch',
            amount=Decimal('12.50'),
            category='Food',
            date=date.today(),
            user=self.user,
        )

    def test_login_required(self):
        response = self.client.get(reverse('expense-list'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('login'), response.url)

    def test_user_only_sees_own_expenses(self):
        Expense.objects.create(
            title='Taxi',
            amount=Decimal('8.00'),
            category='Transport',
            date=date.today(),
            user=self.other,
        )
        self.client.login(username='alice', password='pass12345')
        response = self.client.get(reverse('expense-list'))
        self.assertContains(response, 'Lunch')
        self.assertNotContains(response, 'Taxi')

    def test_cannot_edit_someone_elses_expense(self):
        self.client.login(username='bob', password='pass12345')
        response = self.client.get(reverse('expense-update', args=[self.expense.pk]))
        self.assertEqual(response.status_code, 404)

    def test_amount_must_be_positive(self):
        self.client.login(username='alice', password='pass12345')
        response = self.client.post(
            reverse('expense-create'),
            {
                'title': 'Invalid',
                'amount': '0',
                'category': 'Food',
                'date': date.today().isoformat(),
            },
        )
        self.assertEqual(Expense.objects.filter(title='Invalid').count(), 0)
        self.assertEqual(response.status_code, 200)

    def test_create_associates_logged_in_user(self):
        self.client.login(username='alice', password='pass12345')
        self.client.post(
            reverse('expense-create'),
            {
                'title': 'Coffee',
                'amount': '3.50',
                'category': 'Food',
                'date': date.today().isoformat(),
            },
        )
        expense = Expense.objects.get(title='Coffee')
        self.assertEqual(expense.user, self.user)
