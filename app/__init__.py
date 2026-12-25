from flask import Flask
from app.extensions import db, migrate
from app.config import config_by_name

def create_app(config_name='development'):
    app = Flask(__name__)

   
    config_class = config_by_name[config_name]

    
    app.config.from_object(config_class)

    
    if config_name == 'production' and not app.config.get('SQLALCHEMY_DATABASE_URI'):
        raise ValueError('DATABASE_URL must be set in production')

    
    db.init_app(app)
    migrate.init_app(app, db)

    from app.routes import main
    app.register_blueprint(main)

    return app