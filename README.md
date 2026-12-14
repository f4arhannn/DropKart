# DropKart

A small e-commerce prototype built with **Django**. Customers can register, browse products, add items to a cart and check out. Store owners manage products and orders from the Django admin.

> This is a learning project, not production software. Payments are not implemented.

## Features

- Product catalogue with image, price and description
- Product list page (4 products per row, using a custom template filter)
- Product detail page with an "Add to cart" form
- Customer registration and login
- Shopping cart: add items, merge repeated items, remove items, live total
- Checkout that confirms the order and stores the total price
- Order status tracking (cart, confirmed, processed, delivered, rejected)
- Soft delete for products, customers and orders (marked as deleted, not removed)
- Django admin for managing products, customers and orders
- Responsive layout (HTML and CSS, no framework)

## Tech stack

| Part | Technology |
|---|---|
| Language | Python 3.13 |
| Framework | Django 6.1 |
| Database | SQLite (Django default) |
| Images | Pillow |
| Frontend | HTML, CSS, a little JavaScript, Font Awesome |

## Project structure

```
dropkart/
├── manage.py
├── dropkart/        project settings and main URLs
├── products/        product model, list and detail views, template filters
├── customer/        customer profile, register and login
├── orders/          cart, ordered items, checkout, template tags
├── themes/          shared layout pieces
├── templates/       HTML templates
├── static/          CSS, images
└── media/           uploaded product images (not in Git)
```

## Getting started (Windows)

1. **Clone the repository**

   ```
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. **Create and activate a virtual environment**

   ```
   python -m venv env
   env\Scripts\activate
   ```

3. **Install the packages**

   ```
   python -m pip install django pillow
   ```

4. **Create the database tables**

   ```
   python manage.py migrate
   ```

5. **Create an admin account**

   ```
   python manage.py createsuperuser
   ```

6. **Start the server**

   ```
   python manage.py runserver
   ```

7. Open http://127.0.0.1:8000 in your browser.

If you run these commands from the folder that contains `manage.py`, you avoid a "can't open file manage.py" error.

## Adding products

The database starts empty, and product images are not stored in the repository.

1. Open http://127.0.0.1:8000/admin and log in with the account from step 5.
2. Go to **Products** and add a few items with title, price, description and image.
3. Visit `/product_list` to see them.

## Main pages

| Address | What it does |
|---|---|
| `/` | Home page |
| `/product_list` | All products |
| `/product_detail/<id>` | One product with the add-to-cart form |
| `/customer/account` | Register and login |
| `/orders/cart` | Shopping cart |
| `/orders/checkout` | Confirms the order (form POST from the cart) |
| `/admin` | Admin site |

## Notes

- The admin account created with `createsuperuser` has no customer profile, so use it for `/admin` only. Register a normal customer account to try the cart.
- `db.sqlite3`, `media/` and the virtual environment are ignored by Git, so each person starts with a fresh database.
- The `SECRET_KEY` in `settings.py` is Django's default development key. Do not reuse it for a real deployment.

## Roadmap

- Payment gateway (for example Razorpay or Stripe)
- Stock levels and out-of-stock handling
- Delivery address and order history for customers
- Email notifications and password reset
- Search, categories and product reviews
- PostgreSQL and cloud storage for images

## Licence

Free to use for learning. Add a licence file (for example MIT) if you want others to reuse the code.
