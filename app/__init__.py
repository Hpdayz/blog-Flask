import os
from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.models.user import db


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ensure upload folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Init extensions
    db.init_app(app)
    CORS(app, supports_credentials=True)

    # Register blueprints
    from app.routes.user import user_bp
    from app.routes.category import category_bp
    from app.routes.article import article_bp

    app.register_blueprint(user_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(article_bp)

    # Create tables
    with app.app_context():
        db.create_all()

    return app
