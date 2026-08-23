from datetime import date

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Sum
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import ExpenseForm, RegisterForm
from .models import Expense


class UserLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('login')


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, 'Account created successfully. Please log in.')
        return super().form_valid(form)


class ExpenseQuerysetMixin(LoginRequiredMixin):
    """Limit queries to expenses owned by the logged-in user."""

    def get_queryset(self):
        return Expense.objects.filter(user=self.request.user)


class ExpenseListView(ExpenseQuerysetMixin, ListView):
    model = Expense
    template_name = 'expenses/expense_list.html'
    context_object_name = 'expenses'

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.GET.get('category')
        date_from = self.request.GET.get('date_from')
        date_to = self.request.GET.get('date_to')

        if category:
            queryset = queryset.filter(category=category)
        if date_from:
            queryset = queryset.filter(date__gte=date_from)
        if date_to:
            queryset = queryset.filter(date__lte=date_to)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        today = date.today()
        monthly_total = (
            Expense.objects.filter(
                user=self.request.user,
                date__year=today.year,
                date__month=today.month,
            ).aggregate(total=Sum('amount'))['total']
            or 0
        )
        context['monthly_total'] = monthly_total
        context['categories'] = Expense.Category.choices
        context['selected_category'] = self.request.GET.get('category', '')
        context['date_from'] = self.request.GET.get('date_from', '')
        context['date_to'] = self.request.GET.get('date_to', '')
        return context


class ExpenseCreateView(LoginRequiredMixin, CreateView):
    model = Expense
    form_class = ExpenseForm
    template_name = 'expenses/expense_form.html'
    success_url = reverse_lazy('expense-list')

    def form_valid(self, form):
        # New expenses always belong to the logged-in user
        form.instance.user = self.request.user
        messages.success(self.request, 'Expense added successfully.')
        return super().form_valid(form)


class ExpenseUpdateView(ExpenseQuerysetMixin, UpdateView):
    model = Expense
    form_class = ExpenseForm
    template_name = 'expenses/expense_form.html'
    success_url = reverse_lazy('expense-list')

    def form_valid(self, form):
        messages.success(self.request, 'Expense updated successfully.')
        return super().form_valid(form)


class ExpenseDeleteView(ExpenseQuerysetMixin, DeleteView):
    model = Expense
    template_name = 'expenses/expense_confirm_delete.html'
    success_url = reverse_lazy('expense-list')

    def form_valid(self, form):
        messages.success(self.request, 'Expense deleted successfully.')
        return super().form_valid(form)
