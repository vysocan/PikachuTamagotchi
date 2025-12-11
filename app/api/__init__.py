from flask import Blueprint

api_bp = Blueprint('api', __name__)

from app.api import pikachu, achievements, minigames, user
