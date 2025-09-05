# app/__init__.py
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Create the app instance
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-production-secret-key-change-this-later'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///sentinel_enterprise.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))

# Import routes (this will register them)
from app import routes

# Create database tables
with app.app_context():
    db.create_all()
    
    # Create default admin user
    from app.models import User
    if not User.query.filter_by(username='admin').first():
        admin = User(username='admin', email='admin@sentinel.local', is_admin=True)
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()