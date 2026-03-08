import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def format_trades_for_prompt(trades):
    formatted = []

    for i, trade in enumerate(trades, 1):
        formatted.append(f"""
Trade {i}:
- Asset: {trade.asset}
- Direction: {trade.direction}
- Result: {trade.result or 'not specified'}
- PnL: {trade.pnl or 'not specified'}
- R:R Ratio: {trade.rr_ratio or 'not specified'}
- Market Session: {trade.market_session or 'not specified'}
- Emotion Before: {trade.emotion_before or 'not specified'}
- Emotion After: {trade.emotion_after or 'not specified'}
- Notes: {trade.notes or 'none'}
""")

    return "\n".join(formatted)


def analyse_trades(trades):
    if not trades:
        return {'feedback': 'No trades found to analyse. Start logging your trades first.'}

    # Format trades into readable text
    trades_text = format_trades_for_prompt(trades)

    # Build the prompt
    prompt = f"""You are an expert trading coach and psychologist analysing a trader's journal.
Your job is to help the trader improve their discipline, risk management and psychology.
Do NOT give financial advice or recommend specific trades.

Here are the trader's recent trades:
{trades_text}

Please provide structured feedback covering:
1. DISCIPLINE — Are they following their trading plan?
2. RISK MANAGEMENT — Are they managing risk consistently?
3. PSYCHOLOGICAL PATTERNS — What emotional patterns do you notice?
4. KEY STRENGTHS — What are they doing well?
5. AREAS TO IMPROVE — What should they focus on?

Keep your response clear, concise and encouraging.
"""

    # Call Groq API
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are an expert trading coach. Never give financial advice or specific trade recommendations."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7,
        max_tokens=1000
    )

    feedback = response.choices[0].message.content
    return {'feedback': feedback}