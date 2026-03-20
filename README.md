# CEDEAR Trader AI 🇦🇷

Dashboard de trading de CEDEARs con análisis por IA (Claude de Anthropic).  
Deploy en Railway — funciona 24/7 desde cualquier navegador.

---

## Estructura del proyecto

```
cedear-trader/
├── app.py              ← Backend Flask (llama a la API de Anthropic)
├── requirements.txt    ← Dependencias Python
├── Procfile            ← Instrucción para Railway/Gunicorn
└── static/
    └── index.html      ← Frontend del dashboard
```

---

## Deploy en Railway (paso a paso)

### 1. Crear cuenta en Railway
- Entrá a https://railway.app
- Registrate con tu cuenta de GitHub (recomendado)

### 2. Subir el proyecto a GitHub
```bash
# En la carpeta del proyecto:
git init
git add .
git commit -m "CEDEAR Trader AI inicial"

# Crear repo en github.com y luego:
git remote add origin https://github.com/TU_USUARIO/cedear-trader.git
git push -u origin main
```

### 3. Crear proyecto en Railway
- En Railway, cliqueá "New Project"
- Elegí "Deploy from GitHub repo"
- Seleccioná tu repo `cedear-trader`
- Railway va a detectar automáticamente el Procfile

### 4. Agregar variable de entorno
- En Railway, ir a tu proyecto → Settings → Variables
- Agregar:
  ```
  ANTHROPIC_API_KEY = sk-ant-api03-TU_KEY_AQUI
  ```
- Obtenés tu key en: https://console.anthropic.com

### 5. Deploy automático
- Railway va a deployar automáticamente
- En ~2 minutos vas a tener una URL tipo: `https://cedear-trader-production.up.railway.app`

---

## Correr localmente (para testear)

```bash
# Instalar dependencias
pip install -r requirements.txt

# Setear la API key (Windows PowerShell)
$env:ANTHROPIC_API_KEY = "sk-ant-api03-TU_KEY"

# Correr el servidor
python app.py
```

Luego abrir: http://localhost:5000

---

## Cómo usar

1. Abrí la URL de Railway en el navegador
2. Cliqueá **GENERAR ANÁLISIS DEL DÍA** para el reporte general
3. Cliqueá cualquier CEDEAR de la lista para análisis individual
4. La IA te va a decir BUY / HOLD / SELL con justificación

> ⚠️ Los precios son simulados (demo). Siempre verificá precios reales en Cocos Capital antes de operar.

---

## Próximos pasos

- Integrar API de Rava Bursátil para precios reales en tiempo real
- Agregar alertas por mail/WhatsApp a las 10:00 y 13:00
- Registrar operaciones y calcular P&L
