from ..models.product import Product


def get_active_products():
    return Product.query.filter_by(is_active=True).all()


def get_product_by_id(product_id):
    return Product.query.get(product_id)
