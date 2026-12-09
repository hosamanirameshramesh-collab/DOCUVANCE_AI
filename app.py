"""
DOCUVANCE AI — Universal Document Intelligence and Structured Reporting Platform.
Main Flask Application Factory & Localhost Entry Point.
"""
import os
from flask import Flask, jsonify, render_template, request

from config import Config, ensure_runtime_directories
from database.db import init_db
from routes.analytics_routes import analytics_bp
from routes.document_routes import document_bp
from routes.intelligence_routes import intelligence_bp
from routes.main_routes import main_bp


def create_app(test_config=None) -> Flask:
    app = Flask(
        __name__,
        template_folder=Config.TEMPLATE_FOLDER,
        static_folder=Config.STATIC_FOLDER,
    )
    app.config.from_object(Config)
    if test_config:
        app.config.update(test_config)

    ensure_runtime_directories()
    init_db()

    app.register_blueprint(main_bp)
    app.register_blueprint(document_bp)
    app.register_blueprint(intelligence_bp)
    app.register_blueprint(analytics_bp)

    @app.context_processor
    def inject_globals():
        return {
            "app_name": Config.APP_NAME,
            "app_subtitle": Config.APP_SUBTITLE,
            "app_tagline": Config.APP_TAGLINE,
            "app_version": Config.VERSION,
        }

    @app.after_request
    def apply_security_headers(response):
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("Referrer-Policy", "same-origin")
        return response

    @app.errorhandler(404)
    def not_found(err):
        if request.path.startswith("/api/"):
            return jsonify({"ok": False, "error": "Resource not found."}), 404
        return render_template("error.html", code=404, message="The requested page was not found."), 404

    @app.errorhandler(413)
    def file_too_large(err):
        return jsonify({"ok": False, "error": "Uploaded request exceeds the 25 MB maximum size limit."}), 413

    @app.errorhandler(500)
    def internal_error(err):
        if request.path.startswith("/api/"):
            return jsonify({"ok": False, "error": "An internal processing error occurred."}), 500
        return render_template("error.html", code=500, message="An unexpected internal error occurred."), 500

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(
        host=os.environ.get("DOCUVANCE_HOST", Config.HOST),
        port=int(os.environ.get("DOCUVANCE_PORT", Config.PORT)),
        debug=False,
    )
