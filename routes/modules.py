from flask import Blueprint, request, jsonify
from extensions.models import Module
from extensions.migrations import db
from extensions.schemas import ModuleInSchema, ModuleOutSchema
from services_ia import generate_quiz

modules_bp = Blueprint("modules", __name__, url_prefix="/modules")


@modules_bp.route("", methods=["POST"])
def create_module():
    data = ModuleInSchema().load(request.json)
    module = Module(**data)
    db.session.add(module)
    db.session.commit()
    return ModuleOutSchema().dump(module), 201


@modules_bp.route("/<int:id>", methods=["PUT"])
def update_module(id):
    module = Module.query.get_or_404(id)
    data = ModuleInSchema().load(request.json)

    for key, value in data.items():
        setattr(module, key, value)

    db.session.commit()
    return ModuleOutSchema().dump(module)


@modules_bp.route("/<int:id>", methods=["DELETE"])
def delete_module(id):
    module = Module.query.get_or_404(id)
    db.session.delete(module)
    db.session.commit()
    return jsonify({"message": "Module supprimé"})


@modules_bp.route("/<int:id>/generate-assessment", methods=["GET"])
def generate_assessment(id):
    module = Module.query.get_or_404(id)

    try:
        quiz = generate_quiz(module.content) 
        return jsonify(quiz)
    except Exception as e:
        return jsonify({
            "error": "Erreur lors de la génération du quiz",
            "details": str(e)
        }), 500