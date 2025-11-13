"""Servicio para búsqueda de documentos."""
from sqlalchemy import or_, and_
from app.models.document import Document
from app.models.tag import Tag


class SearchService:
    """Servicio para búsqueda de documentos."""
    
    @staticmethod
    def search_documents(query=None, tags=None, file_type=None, page=1, per_page=10):
        """
        Buscar documentos por diferentes criterios.
        
        Args:
            query: Término de búsqueda (nombre o descripción)
            tags: Lista de nombres de etiquetas
            file_type: Tipo de archivo
            page: Página actual
            per_page: Documentos por página
            
        Returns:
            Pagination: Objeto de paginación con los resultados
        """
        # Iniciar consulta base
        search_query = Document.query
        
        # Filtrar por término de búsqueda
        if query:
            search_term = f"%{query}%"
            search_query = search_query.filter(
                or_(
                    Document.original_filename.ilike(search_term),
                    Document.description.ilike(search_term)
                )
            )
        
        # Filtrar por etiquetas
        if tags and len(tags) > 0:
            # Filtrar documentos que tengan al menos una de las etiquetas
            search_query = search_query.join(Document.tags).filter(
                Tag.name.in_(tags)
            ).distinct()
        
        # Filtrar por tipo de archivo
        if file_type:
            search_query = search_query.filter(Document.file_type == file_type)
        
        # Ordenar por fecha de subida (más recientes primero)
        search_query = search_query.order_by(Document.upload_date.desc())
        
        # Paginar resultados
        return search_query.paginate(page=page, per_page=per_page, error_out=False)
    
    @staticmethod
    def search_by_name(name, page=1, per_page=10):
        """Buscar documentos por nombre."""
        search_term = f"%{name}%"
        return Document.query.filter(
            Document.original_filename.ilike(search_term)
        ).order_by(Document.upload_date.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
    
    @staticmethod
    def search_by_tags(tag_names, page=1, per_page=10):
        """Buscar documentos que contengan todas las etiquetas especificadas."""
        if not tag_names:
            return Document.query.paginate(page=page, per_page=per_page, error_out=False)
        
        # Filtrar documentos que tengan todas las etiquetas
        query = Document.query
        for tag_name in tag_names:
            query = query.filter(Document.tags.any(Tag.name == tag_name))
        
        return query.order_by(Document.upload_date.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
    
    @staticmethod
    def get_recent_documents(limit=5):
        """Obtener los documentos más recientes."""
        return Document.query.order_by(Document.upload_date.desc()).limit(limit).all()
    
    @staticmethod
    def get_available_file_types():
        """Obtener lista de tipos de archivo disponibles."""
        file_types = Document.query.with_entities(Document.file_type).distinct().all()
        return [ft[0] for ft in file_types]
