from app.models.user import User
from app.extensions import db
import bcrypt

def hash_password(password):
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

def check_password(hashed_password, plain_password):
    """Check if plain password matches hashed password"""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def create_user(username, email, password):
    """Create a new user with hashed password"""
    hashed = hash_password(password)
    user = User(
        username=username,
        email=email,
        password_hash=hashed
    )
    db.session.add(user)
    db.session.commit()
    return user

def get_user_by_id(user_id):
    """Get user by ID"""
    return User.query.get(user_id)

def get_user_by_email(email):
    """Get user by email"""
    return User.query.filter_by(email=email).first()

def get_user_by_username(username):
    """Get user by username"""
    return User.query.filter_by(username=username).first()

def update_user(user_id, **kwargs):
    """Update user fields"""
    user = get_user_by_id(user_id)
    if user:
        # If password is being updated, hash it
        if 'password' in kwargs:
            kwargs['password_hash'] = hash_password(kwargs.pop('password'))
        
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        db.session.commit()
    return user

def delete_user(user_id):
    """Delete user"""
    user = get_user_by_id(user_id)
    if user:
        db.session.delete(user)
        db.session.commit()
        return True
    return False

def verify_user(email, password):
    """Verify user credentials"""
    user = get_user_by_email(email)
    if user and check_password(user.password_hash, password):
        return user
    return None