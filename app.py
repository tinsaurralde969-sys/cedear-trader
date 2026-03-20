import os
import anthropic
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

app = Flask(__name__, static_folder="static")
CORS(app)

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/analyze", methods=["POST"])
def analyze():
    body = request.json
    ticker   = body.get("ticker", "")
    name     = body.get("name", "")
    price    = body.get("price", 0)
    change   = body.get("change", 0)
    vol      = body.get("vol", 0)
    signal   = body.get("signal", "--")
    exchange = body.get("exchange", "")

    from datetime import date
    today = date.today().strftime("%d/%m/%Y")

    prompt = f"""Sos un analista de trading de CEDEARs en Argentina. Hoy es {today}.

El usuario evalúa operar el CEDEAR {ticker} ({name}) en la Bolsa argentina a través de Cocos Capital.

Datos de la sesión de hoy (SIMULADOS para demo):
- Precio actual en ARS: ${price:,.2f}
- Variación del día: {change:.2f}%
- Volumen relativo: {vol:.0f}%
- Señal técnica calculada: {signal}
- Mercado de origen: {exchange}

Proporcioná un análisis breve y práctico en español rioplatense (tuteo, tono directo). Estructura tu respuesta así:

**VEREDICTO:** [BUY / HOLD / SELL] — una frase corta justificando.

**CONTEXTO:** 2-3 oraciones sobre qué está pasando con esta empresa/activo en el mercado actualmente.

**POR QUÉ:** Los 2-3 factores más importantes para la decisión de hoy.

**RIESGO:** El principal riesgo a considerar hoy.

**ENTRADA SUGERIDA:** Si es BUY, precio de entrada y stop loss en ARS. Si es SELL, precio objetivo. Si es HOLD, qué esperar.

**NOTA:** Los precios son simulados para demo. Verificá los precios reales en Cocos Capital antes de operar.

Sé directo y útil. Máximo 250 palabras."""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    return jsonify({"text": message.content[0].text})


@app.route("/api/daily-report", methods=["POST"])
def daily_report():
    body        = request.json
    total       = body.get("total", 0)
    buy_count   = body.get("buyCount", 0)
    sell_count  = body.get("sellCount", 0)
    top_buys    = body.get("topBuys", "")
    top_sells   = body.get("topSells", "")
    session     = body.get("session", "apertura")

    from datetime import date
    today = date.today().strftime("%d/%m/%Y")

    session_label = {
        "apertura": "apertura (10:00)",
        "mediodia": "mediodía (13:00)",
        "completo": "sesión completa"
    }.get(session, "apertura")

    prompt = f"""Sos un analista de trading de CEDEARs en Argentina para {today}, análisis de {session_label}.

El usuario opera desde Cocos Capital. Datos del día (SIMULADOS para demo):
- Total CEDEARs monitoreados: {total}
- Con señal BUY: {buy_count}
- Con señal SELL: {sell_count}
- Principales compras: {top_buys}
- Señales de venta: {top_sells}

Generá un reporte diario en español rioplatense, tono profesional y directo:

1. **PANORAMA DEL DÍA** — qué está pasando en los mercados globales que afecta a los CEDEARs.

2. **TOP 3 OPORTUNIDADES** — los 3 CEDEARs más interesantes para operar hoy, con justificación breve.

3. **EVITAR HOY** — 2 CEDEARs que mejor no tocar hoy y por qué.

4. **ESTRATEGIA RECOMENDADA** — estrategia concreta para la sesión de hoy.

5. **FACTOR CLAVE** — el factor macroeconómico más importante a monitorear hoy.

Máximo 400 palabras. Práctico y accionable."""

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    return jsonify({"text": message.content[0].text})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
