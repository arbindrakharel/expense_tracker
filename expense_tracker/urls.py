"""Root URL configuration for expense_tracker."""

from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('expenses.auth_urls')),
    path('expenses/', include('expenses.urls')),
    path('', RedirectView.as_view(pattern_name='expense-list', permanent=False)),
]
