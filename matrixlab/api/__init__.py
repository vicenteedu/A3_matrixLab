"""Endpoints JSON do laboratório."""
from flask import Blueprint, jsonify
from .matrices import calculate_matrix

api = Blueprint("api", __name__)
api.add_url_rule("/matrices/calculate", view_func=calculate_matrix, methods=["POST"])


@api.get("/health")
def health():
    return jsonify(status="ok", application="MatrixLab", phase=1)
