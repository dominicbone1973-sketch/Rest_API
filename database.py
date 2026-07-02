"""
Database configuration and initialization
"""
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()


def init_db(app):
    """Initialize database with the Flask app"""
    db.init_app(app)
    
    with app.app_context():
        # Import models here to ensure they're registered before creating tables
        from models import Task  # noqa
        db.create_all()


def get_database_url():
    """Get database URL from environment or use default SQLite"""
    return os.getenv('DATABASE_URL', 'sqlite:///tasks.db')
