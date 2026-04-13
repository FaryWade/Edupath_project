from flask import Flask, jsonify
from flask_migrate import Migrate
from extensions.migrations import db
from extensions.schemas import ma
from routes.courses import courses_bp
from routes.modules import modules_bp
import json

app = Flask(__name__)

with open("config.json") as f:
    config = json.load(f)

app.config["SQLALCHEMY_DATABASE_URI"] = config["DATABASE_URL"]
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
ma.init_app(app)
Migrate(app, db)

app.register_blueprint(courses_bp)
app.register_blueprint(modules_bp)

@app.errorhandler(404)
def not_found(e):
    return jsonify({"error": "Ressource non trouvée"}), 404

@app.errorhandler(500)
def server_error(e):
    return jsonify({"error": "Erreur interne"}), 500

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
