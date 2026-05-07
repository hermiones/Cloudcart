import os
from flask import Flask
from .config.default import DefaultConfig
from .extensions import db, migrate, jwt, cors


def create_app():
    env = os.getenv('FLASK_ENV', 'development')
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object(DefaultConfig)
    app.config.from_envvar('FLASK_CONFIG', silent=True)

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    from .api import register_blueprints
    register_blueprints(app)

    app.logger.setLevel('INFO')
    app.logger.info('CloudCart backend initialized in %s mode.', env)

    return app
