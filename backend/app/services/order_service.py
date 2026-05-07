from ..extensions import db
from ..models.cart_item import CartItem
from ..models.order import Order
from ..models.product import Product


def place_order(user_id):
    cart_items = CartItem.query.filter_by(user_id=user_id).all()
    if not cart_items:
        return None

    items = []
    total = 0.0

    for item in cart_items:
        product = Product.query.get(item.product_id)
        if not product or item.quantity > product.inventory:
            return None

        product.inventory -= item.quantity
        item_total = float(product.price) * item.quantity
        items.append({
            'product_id': product.id,
            'name': product.name,
            'quantity': item.quantity,
            'price': float(product.price),
            'subtotal': item_total,
        })
        total += item_total

    order = Order(user_id=user_id, total=total, items=items)
    db.session.add(order)
    CartItem.query.filter_by(user_id=user_id).delete()
    db.session.commit()
    return order
