#!/usr/bin/env python3
"""
Database migration script for CloudCart.
Run this script to create tables and seed initial data.
"""

from app import create_app
from app.extensions import db
from app.models import Product

app = create_app()


def create_tables():
    with app.app_context():
        db.create_all()
        print("Database tables created.")


def seed_products():
    with app.app_context():
        if Product.query.count() == 0:
            products = [
                Product(name='Laptop', description='High-performance laptop', price=999.99, inventory=10),
                Product(name='Mouse', description='Wireless mouse', price=29.99, inventory=50),
                Product(name='Keyboard', description='Mechanical keyboard', price=79.99, inventory=25),
                Product(name='Monitor', description='4K monitor', price=399.99, inventory=15),
                Product(name='Headphones', description='Noise-cancelling headphones', price=149.99, inventory=30),
            ]
            db.session.add_all(products)
            db.session.commit()
            print("Sample products seeded.")
        else:
            print("Products already exist, skipping seed.")


if __name__ == '__main__':
    create_tables()
    seed_products()