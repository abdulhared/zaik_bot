from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.blog import Article

blog_bp = Blueprint('blog', __name__)

@blog_bp.route('/', methods=['GET'])
def get_articles():
    articles = Article.query.filter_by(is_published=True).order_by(Article.published_at.desc()).all()
    return jsonify([a.to_dict() for a in articles]), 200

@blog_bp.route('/<slug>', methods=['GET'])
def get_article(slug):
    a = Article.query.filter_by(slug=slug, is_published=True).first()
    if not a:
        return jsonify({'error': 'Article not found'}), 404
    return jsonify(a.to_dict()), 200
