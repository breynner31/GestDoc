"""Punto de entrada de la aplicación GestDoc."""
import os
from app import create_app, db
from app.models import Document, Tag
from app.utils.file_utils import format_file_size, get_file_icon

# Crear la aplicación
app = create_app(os.getenv('FLASK_ENV', 'development'))

# Registrar filtros de template
@app.template_filter('file_size')
def file_size_filter(size_bytes):
    """Filtro para formatear tamaños de archivo."""
    return format_file_size(size_bytes)

@app.template_filter('file_icon')
def file_icon_filter(file_type):
    """Filtro para obtener iconos de archivo."""
    return get_file_icon(file_type)

# Contexto del shell para facilitar debugging
@app.shell_context_processor
def make_shell_context():
    """Agregar objetos al contexto del shell de Flask."""
    return {
        'db': db,
        'Document': Document,
        'Tag': Tag
    }

# Comando personalizado para inicializar la base de datos
@app.cli.command()
def initdb():
    """Inicializar la base de datos."""
    db.create_all()
    print('Base de datos inicializada.')

# Comando para crear datos de ejemplo
@app.cli.command()
def seed():
    """Crear datos de ejemplo."""
    # Crear etiquetas de ejemplo
    tags_data = [
        {'name': 'Importante', 'color': '#dc3545'},
        {'name': 'Trabajo', 'color': '#0d6efd'},
        {'name': 'Personal', 'color': '#198754'},
        {'name': 'Facturas', 'color': '#ffc107'},
        {'name': '2025', 'color': '#6c757d'}
    ]
    
    for tag_data in tags_data:
        tag = Tag.query.filter_by(name=tag_data['name']).first()
        if not tag:
            tag = Tag(**tag_data)
            db.session.add(tag)
    
    db.session.commit()
    print('Datos de ejemplo creados.')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
