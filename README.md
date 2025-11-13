# 📁 GestDoc - Sistema de Gestión Documental

<div align="center">


### Gestiona, organiza y encuentra tus documentos de forma intuitiva

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![SQLite](https://img.shields.io/badge/SQLite-3-lightblue.svg)](https://www.sqlite.org/)

</div>

---

##  Descripción

GestDoc es una aplicación web desarrollada con Flask y SQLite que permite gestionar documentos de manera eficiente. Cuenta con un sistema de etiquetas, búsqueda avanzada y una interfaz moderna y responsive.

##  Características Principales

-  **Subida de Documentos**: Soporte para múltiples formatos (PDF, DOCX, XLSX, TXT)
-  **Sistema de Etiquetas**: Organiza documentos con etiquetas personalizables y colores
-  **Búsqueda Avanzada**: Filtra por nombre, etiquetas y tipo de archivo
-  **Dashboard Informativo**: Visualiza estadísticas y documentos recientes
-  **Interfaz Moderna**: Diseño responsive con Bootstrap 5
-  **Base de Datos SQLite**: Ligera y sin configuración adicional

##  Capturas de Pantalla

### Dashboard Principal
![Dashboard](assets/home.png)

### Lista de Documentos
![Documentos](assets/documentos.png)

### Subir Documento
![Upload](assets/subirDocumento.png)

### Búsqueda Avanzada
![Búsqueda](assets/buscarDocumento.png)

### Gestión de Etiquetas
![Etiquetas](assets/Captura%20de%20pantalla%202025-11-13%20170119.png)

## 🚀 Inicio Rápido

### Prerrequisitos

- Python 3.8 o superior
- pip

### Instalación



1. **Crear y activar entorno virtual**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

2. **Instalar dependencias**

```bash
pip install -r requirements.txt
```

3. **Ejecutar la aplicación**

```bash
python run.py
```

4. **Acceder a la aplicación**

Abre tu navegador en: **http://127.0.0.1:5000**

##  Base de Datos

La aplicación utiliza SQLite como base de datos, la cual se crea automáticamente al ejecutar la aplicación por primera vez.

### Crear datos de ejemplo (opcional)

```bash
python run.py seed
```

Este comando crea etiquetas predefinidas para empezar a usar la aplicación.

### Estructura de la BD

- **documents**: Almacena información de los documentos
- **tags**: Gestiona las etiquetas
- **document_tags**: Relación muchos a muchos entre documentos y etiquetas

##  Estructura del Proyecto

```
GestDoc/
├── app/                    # Aplicación principal
│   ├── models/            # Modelos de datos (Document, Tag)
│   ├── routes/            # Controladores y rutas
│   ├── services/          # Lógica de negocio
│   └── utils/             # Utilidades y validadores
├── config/                # Configuración
├── static/                # Archivos estáticos (CSS, JS)
├── templates/             # Templates HTML
├── uploads/               # Documentos subidos
├── instance/              # Base de datos SQLite
├── requirements.txt       # Dependencias
└── run.py                # Punto de entrada
```

##  Tecnologías

- **Backend**: Flask 3.0
- **Base de Datos**: SQLite + SQLAlchemy
- **Frontend**: Bootstrap 5, Font Awesome
- **Migraciones**: Flask-Migrate

##  Uso

### Subir Documentos
1. Haz clic en "Subir Documento"
2. Selecciona un archivo (PDF, DOCX, XLSX, TXT)
3. Agrega una descripción y etiquetas
4. Presiona "Subir Documento"

### Buscar Documentos
1. Ve a la sección "Buscar"
2. Filtra por nombre, etiquetas o tipo de archivo
3. Visualiza, descarga o edita documentos

### Gestionar Etiquetas
1. Accede a "Etiquetas"
2. Crea nuevas etiquetas con colores personalizados
3. Asócialas a tus documentos

##  Configuración Avanzada


```

### Comandos Útiles

```bash
# Inicializar base de datos
python run.py initdb

# Crear datos de ejemplo
python run.py seed

# Acceder al shell de Flask
flask shell
```

##  Solución de Problemas

**Error al crear la base de datos**: La carpeta `instance/` se crea automáticamente. Si tienes problemas, verifica los permisos.

**Archivos no se suben**: Verifica que la carpeta `uploads/` tenga permisos de escritura.

**Error de módulos**: Asegúrate de tener el entorno virtual activado e instaladas las dependencias.

##  Contribuciones

Las contribuciones son bienvenidas. Para cambios importantes:

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request



## 📧 Contacto

Para preguntas o sugerencias, abre un issue en el repositorio.

