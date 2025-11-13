"""Modelos de la aplicación."""
from app.models.document import Document, document_tags
from app.models.tag import Tag

__all__ = ['Document', 'Tag', 'document_tags']
