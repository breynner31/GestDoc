"""Utilidades de validación."""
import re


def validate_tag_name(tag_name):
    """
    Validar nombre de etiqueta.
    
    Args:
        tag_name: Nombre de la etiqueta
        
    Returns:
        tuple: (bool, str) - (es_válido, mensaje_error)
    """
    if not tag_name or not tag_name.strip():
        return False, "El nombre de la etiqueta no puede estar vacío"
    
    if len(tag_name) > 50:
        return False, "El nombre de la etiqueta no puede exceder 50 caracteres"
    
    # Solo letras, números, espacios, guiones y guiones bajos
    if not re.match(r'^[a-zA-Z0-9áéíóúÁÉÍÓÚñÑ\s_-]+$', tag_name):
        return False, "El nombre de la etiqueta contiene caracteres no permitidos"
    
    return True, ""


def validate_color(color):
    """
    Validar código de color hexadecimal.
    
    Args:
        color: Código de color (ej: #FF5733)
        
    Returns:
        bool: True si es válido
    """
    if not color:
        return False
    
    # Formato hexadecimal válido
    return bool(re.match(r'^#[0-9A-Fa-f]{6}$', color))


def validate_description(description, max_length=1000):
    """
    Validar descripción.
    
    Args:
        description: Texto de la descripción
        max_length: Longitud máxima permitida
        
    Returns:
        tuple: (bool, str) - (es_válido, mensaje_error)
    """
    if description and len(description) > max_length:
        return False, f"La descripción no puede exceder {max_length} caracteres"
    
    return True, ""
