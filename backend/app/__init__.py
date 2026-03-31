# app/__init__.py
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from .config import Config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    CORS(
        app,
        resources={r"/*": {"origins": "*"}},
        supports_credentials=True
    )

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    # Register routes
    from .routes.auth import auth_bp
    from .routes.expenses import expenses_bp
    from .routes.income import income_bp
    from .routes.dashboard import dashboard_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(expenses_bp, url_prefix='/expenses')
    app.register_blueprint(income_bp, url_prefix='/income')
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')

    return app



# app/__init__.py
# from flask import Flask, app
# from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate
# from flask_jwt_extended import JWTManager
# from .config import Config

# db = SQLAlchemy()
# migrate = Migrate()
# jwt = JWTManager()


# def create_app(config_class=Config):
#     app = Flask(__name__)
#     app.config.from_object(config_class)

#     db.init_app(app)
#     migrate.init_app(app, db)
#     jwt.init_app(app)

#     # Register routes
#     from .routes.auth import auth_bp
#     from .routes.expenses import expenses_bp
#     from .routes.income import income_bp
#     app.register_blueprint(auth_bp, url_prefix='/auth')
#     app.register_blueprint(expenses_bp, url_prefix="/expenses")
#     app.register_blueprint(income_bp, url_prefix='/income')

#     return app