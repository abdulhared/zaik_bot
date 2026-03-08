from app.extensions import db
from datetime import datetime

class Article(db.Model):
    __tablename__ = 'articles'

    id               = db.Column(db.Integer, primary_key=True)
    title            = db.Column(db.String(255), nullable=False)
    slug             = db.Column(db.String(255), unique=True, nullable=False)  # SEO URL
    content          = db.Column(db.Text, nullable=False)
    meta_description = db.Column(db.String(160), nullable=True)                # SEO meta tag
    author           = db.Column(db.String(100), nullable=True)
    is_published     = db.Column(db.Boolean, default=False)
    published_at     = db.Column(db.DateTime, nullable=True)
    created_at       = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':               self.id,
            'title':            self.title,
            'slug':             self.slug,
            'content':          self.content,
            'meta_description': self.meta_description,
            'author':           self.author,
            'is_published':     self.is_published,
            'published_at':     self.published_at.isoformat() if self.published_at else None,
            'created_at':       self.created_at.isoformat()
        }