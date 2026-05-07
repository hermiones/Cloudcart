from flask import Blueprint
from .auth import auth_bp
from .products import products_bp
from .cart import cart_bp
from .checkout import checkout_bp
from .health import health_bp
from .errors import register_error_handlers


def register_blueprints(app):
    api_bp = Blueprint('api', __name__, url_prefix='/api')
    api_bp.register_blueprint(auth_bp)
    api_bp.register_blueprint(products_bp)
    api_bp.register_blueprint(cart_bp)
    api_bp.register_blueprint(checkout_bp)

    app.register_blueprint(api_bp)
    app.register_blueprint(health_bp)
    register_error_handlers(app)
