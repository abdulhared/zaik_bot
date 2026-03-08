from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.trade import Trade
from app.services.ai_service import analyse_trades

ai_bp = Blueprint('ai', __name__)

# ── AI Insights ───────────────────────────────────────
@ai_bp.route('/analyse', methods=['POST'])
@jwt_required()
def get_ai_insights():
    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).order_by(Trade.date_time.desc()).limit(20).all()
    insights = analyse_trades(trades)
    return jsonify(insights), 200