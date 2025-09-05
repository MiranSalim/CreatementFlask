from flask import Flask
from dotenv import load_dotenv
from .config import Config
from .controllers.title_controller import titles_bp

def create_app() -> Flask:
    load_dotenv()
    app = Flask(__name__)
    app.config.from_object(Config())

    app.register_blueprint(titles_bp)
    return app