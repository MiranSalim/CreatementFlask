# app/controllers/title_controller.py
from flask import Blueprint, jsonify


class TitleController:
    def __init__(self):
        self.blueprint = Blueprint("titles", __name__, url_prefix="/api/titles")
        self._register_routes()

    def _register_routes(self):
        self.blueprint.add_url_rule("", "list_titles", self.list_titles, methods=["GET"])

    def list_titles(self):
        # Hardcoded data for initial testing
        return jsonify([
            {"id": 1, "name": "The Matrix", "type": "movie", "release_year": 1999}
        ])


# Create blueprint instance
titles_bp = TitleController().blueprint