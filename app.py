import os
import platform
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DevOps CI/CD | Producción</title>
  <style>
    :root {
      --bg: #0b0f19;
      --card: #111827;
      --border: #1f2937;
      --accent: #38bdf8;
      --accent-2: #818cf8;
      --green: #10b981;
      --text: #f3f4f6;
      --muted: #9ca3af;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: radial-gradient(circle at top right, #172554 0%, var(--bg) 45%);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 1.5rem;
    }
    .container {
      width: 100%;
      max-width: 720px;
      background: rgba(17, 24, 39, 0.85);
      backdrop-filter: blur(12px);
      border: 1px solid var(--border);
      border-radius: 20px;
      padding: 2.25rem;
      box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.6);
    }
    .badge {
      display: inline-flex;
      align-items: center;
      gap: 0.5rem;
      background: rgba(16, 185, 129, 0.12);
      color: var(--green);
      border: 1px solid rgba(16, 185, 129, 0.3);
      padding: 0.35rem 0.85rem;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 600;
      margin-bottom: 1.25rem;
    }
    .dot {
      width: 8px;
      height: 8px;
      background: var(--green);
      border-radius: 50%;
      box-shadow: 0 0 8px var(--green);
      animation: pulse 1.8s infinite;
    }
    @keyframes pulse {
      0%, 100% { opacity: 1; }
      50% { opacity: 0.4; }
    }
    h1 {
      font-size: 2rem;
      line-height: 1.2;
      background: linear-gradient(135deg, #fff 30%, var(--accent) 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      margin-bottom: 0.6rem;
    }
    .subtitle {
      color: var(--muted);
      font-size: 1rem;
      line-height: 1.5;
      margin-bottom: 1.75rem;
    }
    .pipeline {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(135px, 1fr));
      gap: 0.75rem;
      margin-bottom: 1.75rem;
    }
    .step {
      background: rgba(31, 41, 55, 0.55);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 0.9rem;
      text-align: center;
    }
    .step span {
      display: block;
      font-size: 0.75rem;
      color: var(--accent);
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      margin-bottom: 0.25rem;
    }
    .step strong {
      font-size: 0.92rem;
      color: var(--text);
    }
    .meta {
      background: #0d1322;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1rem 1.25rem;
      display: grid;
      gap: 0.65rem;
      font-size: 0.88rem;
      margin-bottom: 1.5rem;
    }
    .meta-row {
      display: flex;
      justify-content: space-between;
      gap: 1rem;
      border-bottom: 1px solid rgba(31, 41, 55, 0.7);
      padding-bottom: 0.5rem;
    }
    .meta-row:last-child { border-bottom: none; padding-bottom: 0; }
    .meta-label { color: var(--muted); }
    .meta-value { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; color: var(--accent); }
    .actions {
      display: flex;
      flex-wrap: wrap;
      gap: 0.75rem;
      align-items: center;
      margin-bottom: 1.5rem;
    }
    button {
      background: linear-gradient(135deg, var(--accent), var(--accent-2));
      color: #0b0f19;
      border: none;
      padding: 0.65rem 1.2rem;
      border-radius: 10px;
      font-weight: 700;
      font-size: 0.88rem;
      cursor: pointer;
      transition: transform 0.15s ease, opacity 0.15s ease;
    }
    button:hover { transform: translateY(-1px); opacity: 0.92; }
    #health-result {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 0.84rem;
      color: var(--green);
    }
    footer {
      border-top: 1px solid var(--border);
      padding-top: 1rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 0.5rem;
      font-size: 0.82rem;
      color: var(--muted);
    }
  </style>
</head>
<body>
  <main class="container">
    <div class="badge"><span class="dot"></span> Desplegado en Producción</div>
    <h1>Hola Mundo — Práctica Final DevOps</h1>
    <p class="subtitle">
      Aplicación web contenerizada con Docker, validada automáticamente con pruebas unitarias
      y desplegada mediante integración y entrega continua (CI/CD).
    </p>

    <section class="pipeline">
      <div class="step"><span>1. Código</span><strong>GitHub</strong></div>
      <div class="step"><span>2. Tests</span><strong>Pytest OK</strong></div>
      <div class="step"><span>3. Registro</span><strong>Docker Hub</strong></div>
      <div class="step"><span>4. Cloud</span><strong>Render Live</strong></div>
    </section>

    <section class="meta">
      <div class="meta-row">
        <span class="meta-label">ID del Contenedor (Hostname)</span>
        <span class="meta-value">{{ host }}</span>
      </div>
      <div class="meta-row">
        <span class="meta-label">Runtime</span>
        <span class="meta-value">Python {{ python_version }} / Flask</span>
      </div>
      <div class="meta-row">
        <span class="meta-label">Hora UTC del Servidor</span>
        <span class="meta-value">{{ server_time }}</span>
      </div>
    </section>

    <div class="actions">
      <button onclick="checkHealth()">Probar endpoint /health</button>
      <span id="health-result"></span>
    </div>

   <footer>
      <span>Desarrollado por <strong>Angel Sanchez</strong> · <strong>2025-1039</strong></span>
      <span>Software Development · ITLA</span>
    </footer>
  </main>

  <script>
    async function checkHealth() {
      const el = document.getElementById("health-result");
      el.textContent = "Consultando...";
      try {
        const res = await fetch("/health");
        const data = await res.json();
        el.textContent = `HTTP ${res.status} → ${JSON.stringify(data)}`;
      } catch (e) {
        el.textContent = "Error al consultar /health";
      }
    }
  </script>
</body>
</html>
"""


@app.route("/")
def hola_mundo():
    return render_template_string(
        HTML_TEMPLATE,
        host=os.environ.get("HOSTNAME", "contenedor-local"),
        python_version=platform.python_version(),
        server_time=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
    ), 200


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)