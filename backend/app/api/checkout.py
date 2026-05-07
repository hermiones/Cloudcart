from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.cart_item import CartItem
from ..models.order import Order
from ..models.product import Product

checkout_bp = Blueprint('checkout', __name__, url_prefix='/checkout')


@checkout_bp.route('', methods=['POST'])
@jwt_required()
def checkout():
    current_user_id = get_jwt_identity()
    cart_items = CartItem.query.filter_by(user_id=current_user_id).all()
    if not cart_items:
        return jsonify({'message': 'Cart is empty.'}), 400

    items = []
    total = 0.0

    for item in cart_items:
        product = Product.query.get(item.product_id)
        if not product or item.quantity > product.inventory:
            return jsonify({'message': f'Unable to purchase {product.name if product else item.product_id}.'}), 400
        product.inventory -= item.quantity
        item_data = {
            'product_id': product.id,
            'name': product.name,
            'price': float(product.price),
            'quantity': item.quantity,
            'subtotal': float(product.price * item.quantity),
        }
        total += item_data['subtotal']
        items.append(item_data)

    order = Order(user_id=current_user_id, total=float(total), items=items)
    db.session.add(order)
    CartItem.query.filter_by(user_id=current_user_id).delete()
    db.session.commit()

    return jsonify({'message': 'Order created successfully.', 'order': order.to_dict()}), 201
