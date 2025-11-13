"""Rutas para gestión de etiquetas."""
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.services.tag_service import TagService
from app.utils.validators import validate_tag_name, validate_color

tags_bp = Blueprint('tags', __name__)


@tags_bp.route('/')
def list_tags():
    """Listar todas las etiquetas."""
    tags = TagService.get_all_tags()
    return render_template('tags/list.html', tags=tags)


@tags_bp.route('/create', methods=['GET', 'POST'])
def create_tag():
    """Crear una nueva etiqueta."""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        color = request.form.get('color', '#6c757d').strip()
        
        # Validar nombre
        is_valid, error_msg = validate_tag_name(name)
        if not is_valid:
            flash(error_msg, 'danger')
            return redirect(url_for('tags.create_tag'))
        
        # Validar color
        if not validate_color(color):
            flash('Color inválido', 'danger')
            return redirect(url_for('tags.create_tag'))
        
        # Crear etiqueta
        tag = TagService.create_tag(name=name, color=color)
        
        if tag:
            flash(f'Etiqueta "{tag.name}" creada exitosamente', 'success')
            return redirect(url_for('tags.list_tags'))
        else:
            flash('La etiqueta ya existe', 'warning')
            return redirect(url_for('tags.create_tag'))
    
    return render_template('tags/create.html')


@tags_bp.route('/<int:tag_id>')
def view_tag(tag_id):
    """Ver detalles de una etiqueta."""
    tag = TagService.get_tag_by_id(tag_id)
    
    if not tag:
        flash('Etiqueta no encontrada', 'warning')
        return redirect(url_for('tags.list_tags'))
    
    return render_template('tags/view.html', tag=tag)


@tags_bp.route('/<int:tag_id>/edit', methods=['GET', 'POST'])
def edit_tag(tag_id):
    """Editar una etiqueta."""
    tag = TagService.get_tag_by_id(tag_id)
    
    if not tag:
        flash('Etiqueta no encontrada', 'warning')
        return redirect(url_for('tags.list_tags'))
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        color = request.form.get('color', '').strip()
        
        # Validar nombre
        is_valid, error_msg = validate_tag_name(name)
        if not is_valid:
            flash(error_msg, 'danger')
            return redirect(url_for('tags.edit_tag', tag_id=tag_id))
        
        # Validar color
        if not validate_color(color):
            flash('Color inválido', 'danger')
            return redirect(url_for('tags.edit_tag', tag_id=tag_id))
        
        # Actualizar etiqueta
        updated_tag = TagService.update_tag(tag_id=tag_id, name=name, color=color)
        
        if updated_tag:
            flash('Etiqueta actualizada exitosamente', 'success')
            return redirect(url_for('tags.view_tag', tag_id=tag_id))
        else:
            flash('Error al actualizar la etiqueta o el nombre ya existe', 'danger')
    
    return render_template('tags/edit.html', tag=tag)


@tags_bp.route('/<int:tag_id>/delete', methods=['POST'])
def delete_tag(tag_id):
    """Eliminar una etiqueta."""
    if TagService.delete_tag(tag_id):
        flash('Etiqueta eliminada exitosamente', 'success')
    else:
        flash('Error al eliminar la etiqueta', 'danger')
    
    return redirect(url_for('tags.list_tags'))


@tags_bp.route('/api/all')
def api_all_tags():
    """API: Obtener todas las etiquetas."""
    tags = TagService.get_all_tags()
    return jsonify([tag.to_dict() for tag in tags])


@tags_bp.route('/api/popular')
def api_popular_tags():
    """API: Obtener etiquetas populares."""
    limit = request.args.get('limit', 10, type=int)
    tags = TagService.get_popular_tags(limit=limit)
    return jsonify([tag.to_dict() for tag in tags])
