"""Modelo de Documento."""
from datetime import datetime
from app import db


# Tabla de asociación para la relación muchos a muchos
document_tags = db.Table('document_tags',
    db.Column('document_id', db.Integer, db.ForeignKey('documents.id'), primary_key=True),
    db.Column('tag_id', db.Integer, db.ForeignKey('tags.id'), primary_key=True)
)


class Document(db.Model):
    """Modelo para representar documentos."""
    __tablename__ = 'documents'
    
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(255), nullable=False)
    original_filename = db.Column(db.String(255), nullable=False)
    file_path = db.Column(db.String(500), nullable=False)
    file_type = db.Column(db.String(10), nullable=False)
    file_size = db.Column(db.Integer, nullable=False)  # En bytes
    description = db.Column(db.Text, nullable=True)
    upload_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    modified_date = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relación con tags
    tags = db.relationship('Tag', secondary=document_tags, lazy='subquery',
                          backref=db.backref('documents', lazy=True))
    
    def __repr__(self):
        return f'<Document {self.original_filename}>'
    
    def to_dict(self):
        """Convertir el documento a diccionario."""
        return {
            'id': self.id,
            'filename': self.filename,
            'original_filename': self.original_filename,
            'file_path': self.file_path,
            'file_type': self.file_type,
            'file_size': self.file_size,
            'description': self.description,
            'upload_date': self.upload_date.isoformat() if self.upload_date else None,
            'modified_date': self.modified_date.isoformat() if self.modified_date else None,
            'tags': [tag.to_dict() for tag in self.tags]
        }
