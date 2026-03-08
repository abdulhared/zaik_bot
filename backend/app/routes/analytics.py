from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.extensions import db
from app.models.trade import Trade
from app.services.analytics_service import (
    compute_summary,
    compute_equity_curve,
    compute_by_session,
    compute_by_asset,
    compute_calendar
)


analytics_bp = Blueprint('analytics', __name__)

# ── Summary ───────────────────────────────────────────
@analytics_bp.route('/summary', methods=['GET'])
@jwt_required()
def get_summary():
    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).all()
    return jsonify(compute_summary(trades)), 200


# ── Equity Curve ──────────────────────────────────────
@analytics_bp.route('/equity-curve', methods=['GET'])
@jwt_required()
def get_equity_curve():
    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).all()
    return jsonify(compute_equity_curve(trades)), 200


# ── By Session ────────────────────────────────────────
@analytics_bp.route('/by-session', methods=['GET'])
@jwt_required()
def get_by_session():
    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).all()
    return jsonify(compute_by_session(trades)), 200


# ── By Asset ──────────────────────────────────────────
@analytics_bp.route('/by-asset', methods=['GET'])
@jwt_required()
def get_by_asset():
    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).all()
    return jsonify(compute_by_asset(trades)), 200


# ── Calendar ──────────────────────────────────────────
@analytics_bp.route('/calendar', methods=['GET'])
@jwt_required()
def get_calendar():
    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).all()
    return jsonify(compute_calendar(trades)), 200
