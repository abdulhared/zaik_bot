from app.extensions import db, jwt
from app.models.trade import Trade
from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity, jwt_required
from datetime import datetime

trades_bp = Blueprint('trades', __name__)

# ── Create Trade ─────────────────────────────────────
@trades_bp.route('/', methods=['POST'])
@jwt_required()
def create_trade():
    data = request.get_json()
    user_id = get_jwt_identity()

    # convert date_time string to a python datetime object
    try:
        date_time = datetime.fromisoformat(data['date_time'])
    except (ValueError, KeyError):
        return jsonify({'error': 'Invalid or missing date_time format. Use ISO format.'}), 400

    required_fields = ['date_time', 'asset', 'direction', 'lot_size', 'entry_price']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400

    trade = Trade(
        user_id=user_id,
        date_time=date_time,
        asset=data['asset'],
        direction=data['direction'],
        lot_size=data['lot_size'],
        entry_price=data['entry_price'],
        stop_loss=data.get('stop_loss'),
        take_profit=data.get('take_profit'),
        exit_price=data.get('exit_price'),          # ← missing
        risk_per_trade=data.get('risk_per_trade'),  # ← missing
        rr_ratio=data.get('rr_ratio'),              # ← missing
        pnl=data.get('pnl'),                        # ← missing
        result=data.get('result'),                  # ← missing
        market_session=data.get('market_session'),  # ← missing
        emotion_before=data.get('emotion_before'),  # ← missing
        emotion_after=data.get('emotion_after'),    # ← missing
        notes=data.get('notes'),                    # ← missing
        screenshot_before=data.get('screenshot_before'),  # ← missing
        screenshot_after=data.get('screenshot_after'),    # ← missing
    )  
    db.session.add(trade)
    db.session.commit()
    return jsonify(trade.to_dict()), 201

# ── Get All Trades ─────────────────────────────────
@trades_bp.route('/', methods=['GET'])
@jwt_required()
def get_trades():
    user_id = get_jwt_identity()
    trades = Trade.query.filter_by(user_id=user_id).order_by(Trade.created_at.desc()).all()
    return jsonify([trade.to_dict() for trade in trades]), 200

# ── Get Single Trade ───────────────────────────────
@trades_bp.route('/<int:trade_id>', methods=['GET'])
@jwt_required()
def get_trade(trade_id):
    user_id = get_jwt_identity()
    trade = Trade.query.filter_by(id=trade_id, user_id=user_id).first()
    if not trade:
        return jsonify({'error': 'Trade not found'}), 404
    return jsonify(trade.to_dict()), 200

# ── Delete Trade ───────────────────────────────────
@trades_bp.route('/<int:trade_id>', methods=['DELETE'])
@jwt_required()
def delete_trade(trade_id):
    user_id = get_jwt_identity()
    trade = Trade.query.filter_by(id=trade_id, user_id=user_id).first()
    if not trade:
        return jsonify({'error': 'Trade not found'}), 404
    db.session.delete(trade)
    db.session.commit()
    return jsonify({'message': 'Trade deleted successfully'}), 200

# ── Update Trade ───────────────────────────────────
@trades_bp.route('/<int:trade_id>', methods=['PUT'])
@jwt_required()
def update_trade(trade_id):
    user_id = get_jwt_identity()
    trade = Trade.query.filter_by(id=trade_id, user_id=user_id).first()
    if not trade:
        return jsonify({'error': 'Trade not found'}), 404

    data = request.get_json() or {}
    for key, value in data.items():
        if hasattr(trade, key):
            if key == 'date_time':
                if isinstance(value, datetime):
                    setattr(trade, key, value)
                elif value is None:
                    setattr(trade, key, None)
                else:
                    try:
                        parsed = datetime.fromisoformat(value)
                    except (ValueError, TypeError):
                        return jsonify({'error': 'Invalid date_time format. Use ISO format.'}), 400
                    setattr(trade, key, parsed)
            else:
                setattr(trade, key, value)

    db.session.commit()
    return jsonify(trade.to_dict()), 200 
