// Scripts principales para GestDoc

document.addEventListener('DOMContentLoaded', function() {
    // Auto-cerrar alertas después de 5 segundos
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Confirmación antes de eliminar
    const deleteButtons = document.querySelectorAll('[data-confirm-delete]');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('¿Estás seguro de que deseas eliminar este elemento?')) {
                e.preventDefault();
            }
        });
    });

    // Formatear etiquetas en inputs
    const tagInputs = document.querySelectorAll('input[name="tags"]');
    tagInputs.forEach(input => {
        input.addEventListener('blur', function() {
            // Limpiar y formatear etiquetas
            const tags = this.value.split(',')
                .map(tag => tag.trim())
                .filter(tag => tag.length > 0)
                .join(', ');
            this.value = tags;
        });
    });

    // Vista previa del color seleccionado
    const colorInputs = document.querySelectorAll('input[type="color"]');
    colorInputs.forEach(input => {
        const preview = document.createElement('div');
        preview.style.cssText = 'display: inline-block; width: 30px; height: 30px; border-radius: 5px; margin-left: 10px; vertical-align: middle;';
        preview.style.backgroundColor = input.value;
        input.parentNode.appendChild(preview);

        input.addEventListener('input', function() {
            preview.style.backgroundColor = this.value;
        });
    });

    // Animación suave al hacer scroll
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});

// Función para formatear tamaños de archivo
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB', 'GB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round(bytes / Math.pow(k, i) * 100) / 100 + ' ' + sizes[i];
}

// Función para validar archivos antes de subir
function validateFile(file, maxSize = 16 * 1024 * 1024) {
    const allowedExtensions = ['pdf', 'docx', 'doc', 'txt', 'xlsx', 'xls'];
    const extension = file.name.split('.').pop().toLowerCase();
    
    if (!allowedExtensions.includes(extension)) {
        alert('Tipo de archivo no permitido. Solo se permiten: ' + allowedExtensions.join(', '));
        return false;
    }
    
    if (file.size > maxSize) {
        alert('El archivo es demasiado grande. Tamaño máximo: ' + formatFileSize(maxSize));
        return false;
    }
    
    return true;
}
