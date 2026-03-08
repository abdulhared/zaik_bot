from collections import defaultdict


def compute_summary(trades):
    total_trades = len(trades)

    if total_trades == 0:
        return {
            'total_trades': 0,
            'wins':         0,
            'losses':       0,
            'breakevens':   0,
            'win_rate':     0,
            'total_pnl':    0,
            'avg_rr':       0
        }

    wins       = len([t for t in trades if t.result == 'win'])
    losses     = len([t for t in trades if t.result == 'loss'])
    breakevens = len([t for t in trades if t.result == 'breakeven'])
    win_rate   = round((wins / total_trades) * 100, 2)

    pnl_values = [t.pnl for t in trades if t.pnl is not None]
    total_pnl  = round(sum(pnl_values), 2)

    rr_values = [t.rr_ratio for t in trades if t.rr_ratio is not None]
    avg_rr    = round(sum(rr_values) / len(rr_values), 2) if rr_values else 0

    return {
        'total_trades': total_trades,
        'wins':         wins,
        'losses':       losses,
        'breakevens':   breakevens,
        'win_rate':     win_rate,
        'total_pnl':    total_pnl,
        'avg_rr':       avg_rr
    }


def compute_equity_curve(trades):
    sorted_trades = sorted(trades, key=lambda t: t.date_time)
    equity        = []
    running_total = 0

    for trade in sorted_trades:
        if trade.pnl is not None:
            running_total += trade.pnl
            equity.append({
                'date':    trade.date_time.strftime('%Y-%m-%d'),
                'balance': round(running_total, 2)
            })

    return equity


def compute_by_session(trades):
    sessions = defaultdict(lambda: {'trades': 0, 'wins': 0, 'pnl': 0.0})

    for trade in trades:
        session = trade.market_session or 'unknown'
        sessions[session]['trades'] += 1
        if trade.result == 'win':
            sessions[session]['wins'] += 1
        if trade.pnl is not None:
            sessions[session]['pnl'] += trade.pnl

    result = {}
    for session, data in sessions.items():
        result[session] = {
            'trades':   data['trades'],
            'wins':     data['wins'],
            'win_rate': round((data['wins'] / data['trades']) * 100, 2) if data['trades'] > 0 else 0,
            'pnl':      round(data['pnl'], 2)
        }

    return result


def compute_by_asset(trades):
    assets = defaultdict(lambda: {'trades': 0, 'wins': 0, 'pnl': 0.0})

    for trade in trades:
        asset = trade.asset or 'unknown'
        assets[asset]['trades'] += 1
        if trade.result == 'win':
            assets[asset]['wins'] += 1
        if trade.pnl is not None:
            assets[asset]['pnl'] += trade.pnl

    result = {}
    for asset, data in assets.items():
        result[asset] = {
            'trades':   data['trades'],
            'wins':     data['wins'],
            'win_rate': round((data['wins'] / data['trades']) * 100, 2) if data['trades'] > 0 else 0,
            'pnl':      round(data['pnl'], 2)
        }

    return result


def compute_calendar(trades):
    calendar = defaultdict(float)

    for trade in trades:
        if trade.pnl is not None:
            date_key = trade.date_time.strftime('%Y-%m-%d')
            calendar[date_key] += trade.pnl

    result = [
        {'date': date, 'pnl': round(pnl, 2)}
        for date, pnl in sorted(calendar.items())
    ]

    return result