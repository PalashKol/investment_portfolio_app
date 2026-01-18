from flask import Flask
from .config import Config
from .extensions import db, migrate
from .models import Holding   # <-- REQUIRED



def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprints
    from .brokers.routes import brokers_bp
    from .family.routes import family_bp
    from .demat_accounts.routes import demat_bp
    from .reports.routes import reports_bp
    from .routes.account_holder_routes import account_holder_bp


    app.register_blueprint(brokers_bp, url_prefix="/brokers")
    app.register_blueprint(family_bp, url_prefix="/family")
    app.register_blueprint(demat_bp, url_prefix="/demat")
    app.register_blueprint(reports_bp, url_prefix="/reports")

    app.register_blueprint(account_holder_bp, url_prefix="/api")


    return app
