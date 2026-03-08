from app.extensions import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'

    id               = db.Column(db.Integer, primary_key=True)
    username         = db.Column(db.String(80), unique=True, nullable=False)
    email            = db.Column(db.String(120), unique=True, nullable=False)
    password_hash    = db.Column(db.String(255), nullable=False)
    is_verified      = db.Column(db.Boolean, default=False)
    verification_token = db.Column(db.String(255), nullable=True)
    reset_token      = db.Column(db.String(255), nullable=True)
    role             = db.Column(db.String(20), default='user')  # 'user' or 'admin'
    created_at       = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationship — one user has many trades
    trades           = db.relationship('Trade', backref='user', lazy=True)

    def to_dict(self):
        return {
            'id':          self.id,
            'username':    self.username,
            'email':       self.email,
            'is_verified': self.is_verified,
            'role':        self.role,
            'created_at':  self.created_at.isoformat()
        }