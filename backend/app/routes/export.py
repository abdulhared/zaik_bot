import io
import csv
from flask import Blueprint, make_response, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.trade import Trade

export_bp = Blueprint('export', __name__)


@export_bp.route('/csv', methods=['GET'])
@jwt_required()
def export_csv():
    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).order_by(Trade.date_time.desc()).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Date/Time','Asset','Direction','Lot Size','Entry Price',
                     'Stop Loss','Take Profit','Exit Price','Risk','R:R','PnL',
                     'Result','Session','Emotion Before','Emotion After','Notes'])
    for t in trades:
        writer.writerow([
            t.date_time.strftime('%Y-%m-%d %H:%M') if t.date_time else '',
            t.asset, t.direction, t.lot_size, t.entry_price, t.stop_loss,
            t.take_profit, t.exit_price, t.risk_per_trade, t.rr_ratio, t.pnl,
            t.result, t.market_session, t.emotion_before, t.emotion_after, t.notes
        ])
    response = make_response(output.getvalue())
    response.headers['Content-Type']        = 'text/csv'
    response.headers['Content-Disposition'] = 'attachment; filename=zaik_trades.csv'
    return response


@export_bp.route('/pdf', methods=['GET'])
@jwt_required()
def export_pdf():
    try:
        from reportlab.lib.pagesizes import letter, landscape
        from reportlab.lib import colors
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
        from reportlab.lib.units import inch
    except ImportError:
        return jsonify({'error': 'reportlab not installed. Run: pip install reportlab'}), 500

    user_id = get_jwt_identity()
    trades  = Trade.query.filter_by(user_id=user_id).order_by(Trade.date_time.desc()).all()

    buffer = io.BytesIO()
    doc    = SimpleDocTemplate(buffer, pagesize=landscape(letter),
                               topMargin=0.5*inch, bottomMargin=0.5*inch)
    styles = getSampleStyleSheet()
    story  = []
    title_style = ParagraphStyle('t', fontSize=18, fontName='Helvetica-Bold', spaceAfter=6)
    story.append(Paragraph('Zaik Trading Hub — Trade Report', title_style))
    story.append(Paragraph(f'Total trades: {len(trades)}', styles['Normal']))
    story.append(Spacer(1, 0.25*inch))

    headers = ['Date','Asset','Dir','Entry','Exit','R:R','Result','PnL ($)','Session']
    rows = [headers]
    for t in trades:
        rows.append([
            t.date_time.strftime('%Y-%m-%d') if t.date_time else '—',
            t.asset or '—', (t.direction or '').upper(),
            str(t.entry_price or '—'), str(t.exit_price or '—'),
            str(t.rr_ratio or '—'), (t.result or '—').capitalize(),
            (f"+{t.pnl:.2f}" if t.pnl and t.pnl >= 0 else f"{t.pnl:.2f}") if t.pnl else '—',
            (t.market_session or '—').replace('_',' ').title()
        ])
    tbl = Table(rows, repeatRows=1)
    tbl.setStyle(TableStyle([
        ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#1D4ED8')),
        ('TEXTCOLOR',(0,0),(-1,0),colors.white),
        ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),
        ('FONTSIZE',(0,0),(-1,-1),9),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#EFF6FF')]),
        ('GRID',(0,0),(-1,-1),0.4,colors.HexColor('#CBD5E1')),
        ('TOPPADDING',(0,0),(-1,-1),5),
        ('BOTTOMPADDING',(0,0),(-1,-1),5),
    ]))
    story.append(tbl)
    doc.build(story)
    buffer.seek(0)
    response = make_response(buffer.read())
    response.headers['Content-Type']        = 'application/pdf'
    response.headers['Content-Disposition'] = 'attachment; filename=zaik_trades.pdf'
    return response
