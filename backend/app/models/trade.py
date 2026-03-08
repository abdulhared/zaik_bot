from app.extensions import db
from datetime import datetime

class Trade(db.Model):
    __tablename__ = 'trades'

    id               = db.Column(db.Integer, primary_key=True)
    user_id          = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    # Trade details
    date_time        = db.Column(db.DateTime, nullable=False)
    asset            = db.Column(db.String(20), nullable=False)   # e.g. EUR/USD, BTC/USD
    direction        = db.Column(db.String(10), nullable=False)   # 'buy' or 'sell'
    lot_size         = db.Column(db.Float, nullable=False)
    entry_price      = db.Column(db.Float, nullable=False)
    stop_loss        = db.Column(db.Float, nullable=True)
    take_profit      = db.Column(db.Float, nullable=True)
    exit_price       = db.Column(db.Float, nullable=True)
    risk_per_trade   = db.Column(db.Float, nullable=True)         # % or $ amount
    rr_ratio         = db.Column(db.Float, nullable=True)         # e.g. 1.5 = 1:1.5
    pnl              = db.Column(db.Float, nullable=True)         # profit or loss value

    # Result & session
    result           = db.Column(db.String(20), nullable=True)    # 'win', 'loss', 'breakeven'
    market_session   = db.Column(db.String(20), nullable=True)    # 'london', 'new_york', 'asian', 'sydney'

    # Psychology
    emotion_before   = db.Column(db.Text, nullable=True)
    emotion_after    = db.Column(db.Text, nullable=True)

    # Notes & media
    notes            = db.Column(db.Text, nullable=True)
    screenshot_before = db.Column(db.String(500), nullable=True)  # URL
    screenshot_after  = db.Column(db.String(500), nullable=True)  # URL

    created_at       = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id':               self.id,
            'user_id':          self.user_id,
            'date_time':        self.date_time.isoformat() if self.date_time else None,
            'asset':            self.asset,
            'direction':        self.direction,
            'lot_size':         self.lot_size,
            'entry_price':      self.entry_price,
            'stop_loss':        self.stop_loss,
            'take_profit':      self.take_profit,
            'exit_price':       self.exit_price,
            'risk_per_trade':   self.risk_per_trade,
            'rr_ratio':         self.rr_ratio,
            'pnl':              self.pnl,
            'result':           self.result,
            'market_session':   self.market_session,
            'emotion_before':   self.emotion_before,
            'emotion_after':    self.emotion_after,
            'notes':            self.notes,
            'screenshot_before': self.screenshot_before,
            'screenshot_after':  self.screenshot_after,
            'created_at':       self.created_at.isoformat()
        }