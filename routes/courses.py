from flask import Blueprint, request, jsonify
from extensions.models import Course
from extensions.migrations import db
from extensions.schemas import CourseInSchema, CourseOutSchema, CourseWithModulesOutSchema

courses_bp = Blueprint("courses", __name__, url_prefix="/courses")

@courses_bp.route("", methods=["POST"])
def create_course():
    data = CourseInSchema().load(request.json)
    course = Course(**data)
    db.session.add(course)
    db.session.commit()
    return CourseOutSchema().dump(course), 201

@courses_bp.route("", methods=["GET"])
def get_courses():
    courses = Course.query.all()
    return CourseOutSchema(many=True).dump(courses)

@courses_bp.route("/<int:id>", methods=["GET"])
def get_course(id):
    course = Course.query.get_or_404(id)
    return CourseOutSchema().dump(course)

@courses_bp.route("/<int:id>/full", methods=["GET"])
def get_full_course(id):
    course = Course.query.get_or_404(id)
    return CourseWithModulesOutSchema().dump(course)

@courses_bp.route("/<int:id>", methods=["PUT"])
def update_course(id):
    course = Course.query.get_or_404(id)
    data = CourseInSchema().load(request.json)
    for key, value in data.items():
        setattr(course, key, value)
    db.session.commit()
    return CourseOutSchema().dump(course)

@courses_bp.route("/<int:id>", methods=["DELETE"])
def delete_course(id):
    course = Course.query.get_or_404(id)
    db.session.delete(course)
    db.session.commit()
    return jsonify({"message": "Cours supprimé"})
