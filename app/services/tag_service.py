"""Servicio para gestión de etiquetas."""
from app import db
from app.models.tag import Tag


class TagService:
    """Servicio para operaciones con etiquetas."""
    
    @staticmethod
    def create_tag(name, color='#6c757d'):
        """
        Crear una nueva etiqueta.
        
        Args:
            name: Nombre de la etiqueta
            color: Color en formato hexadecimal
            
        Returns:
            Tag: La etiqueta creada o None si ya existe
        """
        existing_tag = Tag.query.filter_by(name=name).first()
        if existing_tag:
            return None
        
        tag = Tag(name=name, color=color)
        db.session.add(tag)
        db.session.commit()
        
        return tag
    
    @staticmethod
    def get_tag_by_id(tag_id):
        """Obtener una etiqueta por su ID."""
        return Tag.query.get(tag_id)
    
    @staticmethod
    def get_tag_by_name(name):
        """Obtener una etiqueta por su nombre."""
        return Tag.query.filter_by(name=name).first()
    
    @staticmethod
    def get_all_tags():
        """Obtener todas las etiquetas ordenadas por nombre."""
        return Tag.query.order_by(Tag.name).all()
    
    @staticmethod
    def update_tag(tag_id, name=None, color=None):
        """
        Actualizar una etiqueta.
        
        Args:
            tag_id: ID de la etiqueta
            name: Nuevo nombre
            color: Nuevo color
            
        Returns:
            Tag: La etiqueta actualizada o None si no existe
        """
        tag = Tag.query.get(tag_id)
        if not tag:
            return None
        
        if name is not None and name != tag.name:
            # Verificar que el nuevo nombre no exista
            existing_tag = Tag.query.filter_by(name=name).first()
            if existing_tag:
                return None
            tag.name = name
        
        if color is not None:
            tag.color = color
        
        db.session.commit()
        return tag
    
    @staticmethod
    def delete_tag(tag_id):
        """
        Eliminar una etiqueta.
        
        Args:
            tag_id: ID de la etiqueta
            
        Returns:
            bool: True si se eliminó correctamente, False si no existe
        """
        tag = Tag.query.get(tag_id)
        if not tag:
            return False
        
        db.session.delete(tag)
        db.session.commit()
        
        return True
    
    @staticmethod
    def get_popular_tags(limit=10):
        """Obtener las etiquetas más usadas."""
        tags = Tag.query.all()
        # Ordenar por número de documentos asociados
        tags_with_count = [(tag, len(tag.documents)) for tag in tags]
        tags_with_count.sort(key=lambda x: x[1], reverse=True)
        
        return [tag for tag, count in tags_with_count[:limit]]
    
    @staticmethod
    def get_tag_statistics():
        """Obtener estadísticas de etiquetas."""
        total_tags = Tag.query.count()
        tags = Tag.query.all()
        
        # Etiquetas con documentos
        tags_with_docs = sum(1 for tag in tags if len(tag.documents) > 0)
        
        # Promedio de documentos por etiqueta
        total_docs = sum(len(tag.documents) for tag in tags)
        avg_docs = round(total_docs / total_tags, 2) if total_tags > 0 else 0
        
        return {
            'total_tags': total_tags,
            'tags_with_documents': tags_with_docs,
            'average_documents_per_tag': avg_docs
        }
