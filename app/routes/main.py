"""Rutas principales de la aplicación."""
from flask import Blueprint, render_template, redirect, url_for
from app.services.document_service import DocumentService
from app.services.search_service import SearchService
from app.services.tag_service import TagService

main_bp = Blueprint('main', __name__)


@main_bp.route('/')
def index():
    """Página principal."""
    # Obtener documentos recientes
    recent_documents = SearchService.get_recent_documents(limit=5)
    
    # Obtener estadísticas
    doc_stats = DocumentService.get_document_statistics()
    tag_stats = TagService.get_tag_statistics()
    
    # Obtener etiquetas populares
    popular_tags = TagService.get_popular_tags(limit=10)
    
    return render_template('index.html',
                         recent_documents=recent_documents,
                         doc_stats=doc_stats,
                         tag_stats=tag_stats,
                         popular_tags=popular_tags)
