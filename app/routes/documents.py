"""Rutas para gestión de documentos."""
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file, current_app, jsonify
from werkzeug.utils import secure_filename
from app.services.document_service import DocumentService
from app.utils.validators import validate_description

documents_bp = Blueprint('documents', __name__)


@documents_bp.route('/')
def list_documents():
    """Listar todos los documentos."""
    page = request.args.get('page', 1, type=int)
    per_page = 12
    
    pagination = DocumentService.get_all_documents(page=page, per_page=per_page)
    
    return render_template('documents/list.html', 
                         pagination=pagination,
                         documents=pagination.items)


@documents_bp.route('/upload', methods=['GET', 'POST'])
def upload_document():
    """Subir un nuevo documento."""
    if request.method == 'POST':
        # Obtener datos del formulario
        file = request.files.get('file')
        description = request.form.get('description', '').strip()
        tags_input = request.form.get('tags', '').strip()
        
        # Validar descripción
        is_valid, error_msg = validate_description(description)
        if not is_valid:
            flash(error_msg, 'danger')
            return redirect(url_for('documents.upload_document'))
        
        # Procesar etiquetas
        tag_names = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
        
        # Guardar documento
        document = DocumentService.save_document(
            file=file,
            description=description,
            tag_names=tag_names,
            upload_folder=current_app.config['UPLOAD_FOLDER'],
            allowed_extensions=current_app.config['ALLOWED_EXTENSIONS']
        )
        
        if document:
            flash(f'Documento "{document.original_filename}" subido exitosamente', 'success')
            return redirect(url_for('documents.view_document', document_id=document.id))
        else:
            flash('Error al subir el documento. Verifica que el archivo sea válido.', 'danger')
            return redirect(url_for('documents.upload_document'))
    
    return render_template('documents/upload.html')


@documents_bp.route('/<int:document_id>')
def view_document(document_id):
    """Ver detalles de un documento."""
    document = DocumentService.get_document_by_id(document_id)
    
    if not document:
        flash('Documento no encontrado', 'warning')
        return redirect(url_for('documents.list_documents'))
    
    return render_template('documents/view.html', document=document)


@documents_bp.route('/<int:document_id>/edit', methods=['GET', 'POST'])
def edit_document(document_id):
    """Editar un documento."""
    document = DocumentService.get_document_by_id(document_id)
    
    if not document:
        flash('Documento no encontrado', 'warning')
        return redirect(url_for('documents.list_documents'))
    
    if request.method == 'POST':
        description = request.form.get('description', '').strip()
        tags_input = request.form.get('tags', '').strip()
        
        # Validar descripción
        is_valid, error_msg = validate_description(description)
        if not is_valid:
            flash(error_msg, 'danger')
            return redirect(url_for('documents.edit_document', document_id=document_id))
        
        # Procesar etiquetas
        tag_names = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
        
        # Actualizar documento
        updated_document = DocumentService.update_document(
            document_id=document_id,
            description=description,
            tag_names=tag_names
        )
        
        if updated_document:
            flash('Documento actualizado exitosamente', 'success')
            return redirect(url_for('documents.view_document', document_id=document_id))
        else:
            flash('Error al actualizar el documento', 'danger')
    
    # Obtener nombres de etiquetas para el formulario
    current_tags = ', '.join([tag.name for tag in document.tags])
    
    return render_template('documents/edit.html', 
                         document=document,
                         current_tags=current_tags)


@documents_bp.route('/<int:document_id>/delete', methods=['POST'])
def delete_document(document_id):
    """Eliminar un documento."""
    if DocumentService.delete_document(document_id):
        flash('Documento eliminado exitosamente', 'success')
    else:
        flash('Error al eliminar el documento', 'danger')
    
    return redirect(url_for('documents.list_documents'))


@documents_bp.route('/<int:document_id>/download')
def download_document(document_id):
    """Descargar un documento."""
    document = DocumentService.get_document_by_id(document_id)
    
    if not document:
        flash('Documento no encontrado', 'warning')
        return redirect(url_for('documents.list_documents'))
    
    return send_file(
        document.file_path,
        as_attachment=True,
        download_name=document.original_filename
    )


@documents_bp.route('/api/stats')
def api_statistics():
    """API: Obtener estadísticas de documentos."""
    stats = DocumentService.get_document_statistics()
    return jsonify(stats)
