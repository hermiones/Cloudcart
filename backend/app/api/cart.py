from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..extensions import db
from ..models.cart_item import CartItem
from ..models.product import Product
from ..models.user import User

cart_bp = Blueprint('cart', __name__, url_prefix='/cart')


@cart_bp.route('', methods=['GET'])
@jwt_required()
def get_cart():
    current_user_id = get_jwt_identity()
    cart_items = CartItem.query.filter_by(user_id=current_user_id).all()
    items = [item.to_dict() for item in cart_items]
    return jsonify({'items': items, 'count': len(items)}), 200


@cart_bp.route('', methods=['POST'])
@jwt_required()
def add_to_cart():
    current_user_id = get_jwt_identity()
    payload = request.get_json() or {}
    product_id = payload.get('product_id')
    quantity = payload.get('quantity', 1)

    if not product_id or quantity < 1:
        return jsonify({'message': 'product_id and quantity are required and quantity must be at least 1.'}), 400

    product = Product.query.get_or_404(product_id)
    if quantity > product.inventory:
        return jsonify({'message': 'Requested quantity exceeds available inventory.'}), 400

    cart_item = CartItem.query.filter_by(user_id=current_user_id, product_id=product_id).first()
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(user_id=current_user_id, product_id=product_id, quantity=quantity)
        db.session.add(cart_item)

    db.session.commit()
    return jsonify({'message': 'Product added to cart.'}), 201
