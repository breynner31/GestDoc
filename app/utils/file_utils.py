"""Utilidades para manejo de archivos."""
import os


def format_file_size(size_bytes):
    """
    Formatear tamaño de archivo en formato legible.
    
    Args:
        size_bytes: Tamaño en bytes
        
    Returns:
        str: Tamaño formateado (ej: "1.5 MB")
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def get_file_icon(file_type):
    """
    Obtener icono de FontAwesome para un tipo de archivo.
    
    Args:
        file_type: Extensión del archivo
        
    Returns:
        str: Clase de icono de FontAwesome
    """
    icons = {
        'pdf': 'fa-file-pdf text-danger',
        'doc': 'fa-file-word text-primary',
        'docx': 'fa-file-word text-primary',
        'xls': 'fa-file-excel text-success',
        'xlsx': 'fa-file-excel text-success',
        'txt': 'fa-file-alt text-secondary',
        'csv': 'fa-file-csv text-info'
    }
    return icons.get(file_type.lower(), 'fa-file text-secondary')


def ensure_directory_exists(directory_path):
    """
    Asegurar que un directorio existe, creándolo si es necesario.
    
    Args:
        directory_path: Ruta del directorio
    """
    os.makedirs(directory_path, exist_ok=True)
