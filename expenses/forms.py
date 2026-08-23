from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Expense, User


class ExpenseForm(forms.ModelForm):
    """Create/update form. Title and amount cannot be empty; amount must be > 0."""

    title = forms.CharField(max_length=200, required=True)
    amount = forms.DecimalField(
        required=True,
        min_value=0.01,
        max_digits=10,
        decimal_places=2,
        error_messages={
            'min_value': 'Amount must be greater than 0.',
            'required': 'Amount cannot be empty.',
        },
    )

    class Meta:
        model = Expense
        fields = ['title', 'amount', 'category', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

    def clean_title(self):
        title = (self.cleaned_data.get('title') or '').strip()
        if not title:
            raise forms.ValidationError('Title cannot be empty.')
        return title


class RegisterForm(UserCreationForm):
    """Simple registration form for new users."""

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username',)
