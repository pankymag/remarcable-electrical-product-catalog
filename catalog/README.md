# Electrical Product Catalog (Django Take-Home)

## Overview
- An electrical product catalog built with Django. Products belong to a category and optionally can carry multiple tags; sample data (12 categories, 12 tags, and 20 products) was entered through the Django admin interface and is also provided as a fixture for convenience.

The catalog page lets users search products by name or description and filter by category and tags. Search and filters can be combined, results are paginated (10 per page), and filter selections are preserved while paging. The implementation focuses on correct model relationships and efficient querysets — combinable Q-object filtering, distinct() to avoid duplicates from the tag join, and select_related/prefetch_related to avoid N+1 queries.

## Setup
- Python version, venv creation/activation (Windows + macOS/Linux)
- pip install -r requirements.txt
- python manage.py migrate
- python manage.py loaddata sample_data   (or seed via admin)
- python manage.py createsuperuser
- python manage.py runserver
- App: http://127.0.0.1:8000/   Admin: /admin/

## Running tests
python manage.py test

## Design decisions
- Category is many-to-one with Product and its foreign key has a deletion policy with PROTECT; 
- Tags are optional and are many-to-many with Product if present.
- Abstract AuditableModel for created/updated
- SKU is unique for a Product
- Product price is in Decimal with non-negative validator
- Search matches name or description and is case-insensitive
- Multiple Tags can be given.  Products are fetched if any is present
- Search by name/description, Category and Tags are all using AND condition
- Has a paginated result and it preserves filters
- distinct() to remove duplicates when tags are filtered
- The product list uses select_related('category') and prefetch_related('tags') to avoid N+1 queries when rendering each product's category and tags. Without them, a page of 10 products would issue ~21 queries; with them, it issues 2
- GET form so searches are bookmarkable
- SQLite for zero-setup review; Postgres can be production choice

## Assumptions
- Sample data entered via admin, exported as fixture for convenience
- Page size 10


## AI use disclosure
- AI assistance was used during development for planning and code review: project structure guidance, a template skeleton and unit-test scaffolding that I adapted and extended, and review feedback on models and view logic. The models, view implementation, data, and final code are my own work, and I can explain all of it.