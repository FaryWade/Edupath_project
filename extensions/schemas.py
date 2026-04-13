from flask_marshmallow import Marshmallow
from marshmallow import fields

ma = Marshmallow()

# ---------- MODULE ----------

class ModuleInSchema(ma.Schema):
    title = fields.Str(required=True)
    content = fields.Str(required=True)
    order = fields.Int(required=True)
    course_id = fields.Int(required=True)

class ModuleOutSchema(ma.Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str()
    content = fields.Str()
    order = fields.Int()
    course_id = fields.Int()

# ---------- COURSE ----------

class CourseInSchema(ma.Schema):
    title = fields.Str(required=True)
    category = fields.Str(required=True)
    author = fields.Str(required=True)

class CourseOutSchema(ma.Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str()
    category = fields.Str()
    author = fields.Str()

class CourseWithModulesOutSchema(CourseOutSchema):
    modules = fields.Nested(ModuleOutSchema, many=True)
