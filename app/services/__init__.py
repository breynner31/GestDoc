"""Servicios de la aplicación."""
from app.services.document_service import DocumentService
from app.services.search_service import SearchService
from app.services.tag_service import TagService

__all__ = ['DocumentService', 'SearchService', 'TagService']
