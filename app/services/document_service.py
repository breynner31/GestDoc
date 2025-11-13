"""Servicio para gestión de documentos."""
import os
import uuid
from werkzeug.utils import secure_filename
from datetime import datetime
from app import db
from app.models.document import Document
from app.models.tag import Tag


class DocumentService:
    """Servicio para operaciones con documentos."""
    
    @staticmethod
    def allowed_file(filename, allowed_extensions):
        """Verificar si el archivo tiene una extensión permitida."""
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in allowed_extensions
    
    @staticmethod
    def save_document(file, description, tag_names, upload_folder, allowed_extensions):
        """
        Guardar un documento en el sistema.
        
        Args:
            file: Archivo subido
            description: Descripción del documento
            tag_names: Lista de nombres de etiquetas
            upload_folder: Carpeta de destino
            allowed_extensions: Extensiones permitidas
            
        Returns:
            Document: El documento guardado o None si hay error
        """
        if not file or file.filename == '':
            return None
        
        if not DocumentService.allowed_file(file.filename, allowed_extensions):
            return None
        
        # Generar nombre único para el archivo
        original_filename = secure_filename(file.filename)
        file_extension = original_filename.rsplit('.', 1)[1].lower()
        unique_filename = f"{uuid.uuid4()}.{file_extension}"
        file_path = os.path.join(upload_folder, unique_filename)
        
        # Guardar el archivo
        file.save(file_path)
        file_size = os.path.getsize(file_path)
        
        # Crear el documento en la base de datos
        document = Document(
            filename=unique_filename,
            original_filename=original_filename,
            file_path=file_path,
            file_type=file_extension,
            file_size=file_size,
            description=description
        )
        
        # Procesar etiquetas
        if tag_names:
            for tag_name in tag_names:
                tag_name = tag_name.strip()
                if tag_name:
                    tag = Tag.query.filter_by(name=tag_name).first()
                    if not tag:
                        tag = Tag(name=tag_name)
                        db.session.add(tag)
                    document.tags.append(tag)
        
        db.session.add(document)
        db.session.commit()
        
        return document
    
    @staticmethod
    def get_document_by_id(document_id):
        """Obtener un documento por su ID."""
        return Document.query.get(document_id)
    
    @staticmethod
    def get_all_documents(page=1, per_page=10):
        """Obtener todos los documentos con paginación."""
        return Document.query.order_by(Document.upload_date.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
    
    @staticmethod
    def update_document(document_id, description=None, tag_names=None):
        """
        Actualizar un documento.
        
        Args:
            document_id: ID del documento
            description: Nueva descripción
            tag_names: Nueva lista de etiquetas
            
        Returns:
            Document: El documento actualizado o None si no existe
        """
        document = Document.query.get(document_id)
        if not document:
            return None
        
        if description is not None:
            document.description = description
        
        if tag_names is not None:
            # Limpiar etiquetas existentes
            document.tags = []
            
            # Agregar nuevas etiquetas
            for tag_name in tag_names:
                tag_name = tag_name.strip()
                if tag_name:
                    tag = Tag.query.filter_by(name=tag_name).first()
                    if not tag:
                        tag = Tag(name=tag_name)
                        db.session.add(tag)
                    document.tags.append(tag)
        
        document.modified_date = datetime.utcnow()
        db.session.commit()
        
        return document
    
    @staticmethod
    def delete_document(document_id):
        """
        Eliminar un documento del sistema.
        
        Args:
            document_id: ID del documento
            
        Returns:
            bool: True si se eliminó correctamente, False si no existe
        """
        document = Document.query.get(document_id)
        if not document:
            return False
        
        # Eliminar el archivo físico
        if os.path.exists(document.file_path):
            os.remove(document.file_path)
        
        # Eliminar de la base de datos
        db.session.delete(document)
        db.session.commit()
        
        return True
    
    @staticmethod
    def get_document_statistics():
        """Obtener estadísticas de documentos."""
        total_documents = Document.query.count()
        total_size = db.session.query(db.func.sum(Document.file_size)).scalar() or 0
        
        # Documentos por tipo
        documents_by_type = db.session.query(
            Document.file_type,
            db.func.count(Document.id)
        ).group_by(Document.file_type).all()
        
        return {
            'total_documents': total_documents,
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'by_type': {file_type: count for file_type, count in documents_by_type}
        }
