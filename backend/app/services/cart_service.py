from ..extensions import db
from ..models.cart_item import CartItem
from ..models.product import Product


def get_cart_for_user(user_id):
    return CartItem.query.filter_by(user_id=user_id).all()


def add_item_to_cart(user_id, product_id, quantity=1):
    product = Product.query.get(product_id)
    if not product or quantity < 1 or quantity > product.inventory:
        return None

    cart_item = CartItem.query.filter_by(user_id=user_id, product_id=product_id).first()
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(user_id=user_id, product_id=product_id, quantity=quantity)
        db.session.add(cart_item)

    db.session.commit()
    return cart_item
