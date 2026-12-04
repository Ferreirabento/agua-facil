from pathlib import Path
import sqlite3
from flask import Flask, current_app, redirect, request, url_for

from config import Config
from . import db
from .routes import bp


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    Path(app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)

    db.init_app(app)
    app.register_blueprint(bp)

    @app.before_request
    def register_access():
        # O registro é pequeno e não armazena dados digitados nos formulários.
        if request.endpoint == "static":
            return
        try:
            connection = db.get_db()
            connection.execute(
                "INSERT INTO acessos (data_hora, metodo, caminho, endereco_ip) VALUES (?, ?, ?, ?)",
                (db.now_iso(), request.method, request.path[:500], (request.remote_addr or "")[:64]),
            )
            connection.commit()
        except sqlite3.Error:
            current_app.logger.exception("Não foi possível registrar o acesso.")

    @app.template_filter("brl")
    def brl_filter(value):
        cents = int(value or 0)
        whole, decimal = divmod(abs(cents), 100)
        formatted = f"{whole:,}".replace(",", ".")
        prefix = "-" if cents < 0 else ""
        return f"{prefix}R$ {formatted},{decimal:02d}"

    @app.template_filter("money_input")
    def money_input_filter(value):
        cents = int(value or 0)
        whole, decimal = divmod(abs(cents), 100)
        formatted = f"{whole:,}".replace(",", ".")
        prefix = "-" if cents < 0 else ""
        return f"{prefix}{formatted},{decimal:02d}"

    @app.template_filter("data_br")
    def data_br_filter(value):
        from datetime import datetime
        try:
            return datetime.fromisoformat(value).strftime("%d/%m/%Y às %H:%M")
        except (TypeError, ValueError):
            return value or "—"

    @app.context_processor
    def inject_globals():
        return {"STATUS_PEDIDO": db.STATUS_PEDIDO}

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app
