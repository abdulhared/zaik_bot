from flask import Flask, jsonify
from .extensions import db, migrate, mail, jwt
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')

    db.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)
    jwt.init_app(app)
    CORS(app)

    from app.models import user, trade, blog

    from app.routes.auth       import auth_bp
    from app.routes.trades     import trades_bp
    from app.routes.analytics  import analytics_bp
    from app.routes.ai_insights import ai_bp
    from app.routes.export     import export_bp
    from app.routes.blog       import blog_bp
    from app.routes.contact    import contact_bp

    app.register_blueprint(auth_bp,      url_prefix='/api/auth')
    app.register_blueprint(trades_bp,    url_prefix='/api/trades')
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')
    app.register_blueprint(ai_bp,        url_prefix='/api/ai')
    app.register_blueprint(export_bp,    url_prefix='/api/export')
    app.register_blueprint(blog_bp,      url_prefix='/api/blog')
    app.register_blueprint(contact_bp,   url_prefix='/api/contact')

    return app
