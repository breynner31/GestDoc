"""Inicialización de la aplicación Flask."""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os

db = SQLAlchemy()
migrate = Migrate()


def create_app(config_name='development'):
    """Factory para crear la aplicación Flask."""
    app = Flask(__name__, 
                template_folder='../templates',
                static_folder='../static')
    
    # Configuración
    from config.config import config
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Registrar blueprints
    from app.routes.documents import documents_bp
    from app.routes.search import search_bp
    from app.routes.tags import tags_bp
    
    app.register_blueprint(documents_bp, url_prefix='/documents')
    app.register_blueprint(search_bp, url_prefix='/search')
    app.register_blueprint(tags_bp, url_prefix='/tags')
    
    # Ruta principal
    from app.routes.main import main_bp
    app.register_blueprint(main_bp)
    
    # Crear directorios necesarios ANTES del contexto de la app
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Crear directorio para la base de datos
    db_uri = app.config.get('SQLALCHEMY_DATABASE_URI', '')
    if db_uri.startswith('sqlite:///'):
        db_path = db_uri.replace('sqlite:///', '')
        db_dir = os.path.dirname(db_path)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)
    
    # Inicializar base de datos
    with app.app_context():
        db.create_all()
    
    return app
