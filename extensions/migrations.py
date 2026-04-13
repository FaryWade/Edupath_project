from flask_sqlalchemy import SQLAlchemy


# Instance globale
db = SQLAlchemy()


# Initialisation DB
def init_db(app):
    db.init_app(app)


    with app.app_context():
        db.create_all()