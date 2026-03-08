from flask import Blueprint, request, jsonify

contact_bp = Blueprint('contact', __name__)

@contact_bp.route('/', methods=['POST'])
def contact():
    data    = request.get_json()
    name    = data.get('name', '').strip()
    email   = data.get('email', '').strip()
    message = data.get('message', '').strip()
    if not name or not email or not message:
        return jsonify({'error': 'Name, email and message are required'}), 400
    # TODO: integrate Flask-Mail to send email
    return jsonify({'message': 'Message received. We will get back to you soon!'}), 200
