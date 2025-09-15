
from __future__ import annotations
import os, logging
from flask import Flask, render_template, jsonify
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def _base_dir():
    # /path
    return os.path.abspath(os.path.join(os.path.dirname(__file__), os.pardir))

def create_app():
    from .config import Config
    from .routes import tasks_bp

    base_dir = _base_dir()
    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "templates"),
        static_folder=os.path.join(base_dir, "static"),
        instance_path=os.path.join(base_dir, "instance"),  # ok se não existir
        instance_relative_config=True,
    )
    app.config.from_object(Config)

    db.init_app(app)
    app.register_blueprint(tasks_bp)

    # Rota de diagostico
    @app.route("/__diag__")
    def diag():
        return jsonify({
            "cwd": os.getcwd(),
            "base_dir": base_dir,
            "template_folder": app.template_folder,
            "static_folder": app.static_folder,
        })


    @app.errorhandler(404)
    def not_found(err):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def internal_error(err):
        app.logger.exception("Erro interno")
        return render_template("500.html"), 500

    # garantia existencia do DB
    with app.app_context():
        db.create_all()

    # log simples
    app.logger.setLevel(logging.INFO)

    return app
