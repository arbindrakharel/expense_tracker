# Expense Tracker

Django web app for tracking personal expenses. Authenticated users can create, view, update, and delete their own expenses.

## Setup

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install Django:

```bash
pip install -r requirements.txt
```

3. Apply database migrations:

```bash
python manage.py migrate
```

4. Create a superuser (optional, for `/admin/`):

```bash
python manage.py createsuperuser
```

5. Run the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. You will be redirected to the login page if you are not signed in.

## How to test

1. Register a new account at `/accounts/register/`, then log in at `/accounts/login/`.
2. Add an expense at `/expenses/create/` (title and amount are required; amount must be greater than 0).
3. Confirm it appears on `/expenses/`.
4. Edit an expense from the table (`/expenses/<id>/edit/`).
5. Delete an expense (`/expenses/<id>/delete/`).
6. Optionally filter by category (`/expenses/?category=Food`) or date range.
7. Confirm the list page shows the total for the current month.
8. Log out using the button in the header.

Unauthenticated visits to expense pages redirect to login. Users can only see and change their own expenses.

## Approach

- Project `expense_tracker` and app `expenses` use SQLite and Django’s built-in auth.
- A custom `User` model (`AbstractUser`) is used so authentication can grow without a later user-table swap.
- Expense pages are class-based views (`ListView`, `CreateView`, `UpdateView`, `DeleteView`) protected with `LoginRequiredMixin`. Querysets are filtered by the logged-in user so other people’s records cannot be edited or deleted.
- New expenses are assigned `request.user` in `ExpenseCreateView.form_valid`.
- Forms validate non-empty title/amount and amount greater than 0. Success messages use Django’s messages framework.
- Bonus features: category/date filters, a registration page, and current-month totals on the list page.
