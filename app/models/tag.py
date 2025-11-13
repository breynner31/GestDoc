"""Modelo de Etiqueta."""
from datetime import datetime
from app import db


class Tag(db.Model):
    """Modelo para representar etiquetas."""
    __tablename__ = 'tags'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    color = db.Column(db.String(7), default='#6c757d')  # Color hexadecimal
    created_date = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f'<Tag {self.name}>'
    
    def to_dict(self):
        """Convertir la etiqueta a diccionario."""
        return {
            'id': self.id,
            'name': self.name,
            'color': self.color,
            'created_date': self.created_date.isoformat() if self.created_date else None,
            'document_count': len(self.documents) if hasattr(self, 'documents') else 0
        }
