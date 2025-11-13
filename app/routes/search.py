"""Rutas para búsqueda de documentos."""
from flask import Blueprint, render_template, request, jsonify
from app.services.search_service import SearchService

search_bp = Blueprint('search', __name__)


@search_bp.route('/')
def search():
    """Búsqueda de documentos."""
    # Obtener parámetros de búsqueda
    query = request.args.get('q', '').strip()
    tags_input = request.args.get('tags', '').strip()
    file_type = request.args.get('type', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = 12
    
    # Procesar etiquetas
    tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()] if tags_input else None
    
    # Realizar búsqueda
    pagination = SearchService.search_documents(
        query=query if query else None,
        tags=tags,
        file_type=file_type if file_type else None,
        page=page,
        per_page=per_page
    )
    
    # Obtener tipos de archivo disponibles
    available_types = SearchService.get_available_file_types()
    
    return render_template('search/results.html',
                         pagination=pagination,
                         documents=pagination.items,
                         query=query,
                         tags=tags_input,
                         file_type=file_type,
                         available_types=available_types)


@search_bp.route('/api/search')
def api_search():
    """API: Búsqueda de documentos."""
    query = request.args.get('q', '').strip()
    tags_input = request.args.get('tags', '').strip()
    file_type = request.args.get('type', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    
    # Procesar etiquetas
    tags = [tag.strip() for tag in tags_input.split(',') if tag.strip()] if tags_input else None
    
    # Realizar búsqueda
    pagination = SearchService.search_documents(
        query=query if query else None,
        tags=tags,
        file_type=file_type if file_type else None,
        page=page,
        per_page=per_page
    )
    
    # Convertir resultados a JSON
    results = {
        'documents': [doc.to_dict() for doc in pagination.items],
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': pagination.page,
        'has_next': pagination.has_next,
        'has_prev': pagination.has_prev
    }
    
    return jsonify(results)
