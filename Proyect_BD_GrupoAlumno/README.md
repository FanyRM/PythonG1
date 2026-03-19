# Sistema de Gestión de Grupos

Sistema completo para gestionar grupos y alumnos en MongoDB usando Python y Tkinter.

## Estructura del Proyecto

```
Proyect_BD_GrupoAlumno/
├── python/
│   └── Grupo/
│       ├── __init__.py
│       └── funciones_grupo.py    # Funciones backend
├── Tkinter/
│   └── VenGestionGrupo.py        # Interfaz gráfica
├── run_gestion_grupos.py         # Script de lanzamiento
└── test_import.py                # Script de prueba
```

## Requisitos

- Python 3.x
- MongoDB instalado y ejecutándose
- pymongo: `pip install pymongo`
- tkinter (incluido con Python)

## Base de Datos

- **Base de datos**: BD_GrupoAlumno
- **Colecciones**: 
  - Grupo: {_id, cveGru, nomGru}
  - Alumno: {_id, cveAlu, nomAlu, edaAlu, cveGru}

## Cómo Ejecutar

### Opción 1: Script de lanzamiento (Recomendado)
```bash
python C:\PythonG1\Proyect_BD_GrupoAlumno\run_gestion_grupos.py
```

### Opción 2: Directamente
```bash
python C:\PythonG1\Proyect_BD_GrupoAlumno\Tkinter\VenGestionGrupo.py
```

### Opción 3: Probar importaciones
```bash
python C:\PythonG1\Proyect_BD_GrupoAlumno\test_import.py
```

## Funcionalidades

### Operaciones CRUD
- ✅ **Crear**: Crear nuevos grupos
- ✅ **Editar**: Modificar grupos existentes
- ✅ **Eliminar**: Eliminar grupos (y sus alumnos asociados)
- ✅ **Buscar**: Buscar por clave y/o nombre
- ✅ **Limpiar**: Limpiar campos de entrada

### Importar/Exportar
- ✅ Exportar a CSV, JSON, XML
- ✅ Importar desde CSV, JSON, XML

### Operaciones Especiales
- ✅ **Generar Backup**: Crea backup en C:\Backup_Mongo
- ✅ **Restaurar Grupos**: Restaura desde archivo de backup
- ✅ **Eliminar Todos**: Elimina todos los grupos y alumnos

### Características de la Interfaz
- Tabla interactiva con todos los grupos
- Selección de grupos desde la tabla
- Ventanas modales para errores y éxitos
- Ventanas de confirmación para operaciones críticas
- Colores distintivos para cada operación

## Notas Importantes

1. **Eliminación en cascada**: Al eliminar un grupo, se eliminan automáticamente todos los alumnos asociados

2. **Backups**: Se generan con timestamp en formato `backup_grupos_YYYYMMDD_HHMMSS.json`

3. **Búsqueda flexible**: Puedes buscar por clave, nombre o ambos (case-insensitive)

4. **Validaciones**: Todas las operaciones tienen validación de errores

## Solución de Problemas

### Error de importación
Si hay problemas con las importaciones, verifica:
1. Que MongoDB esté ejecutándose
2. Que pymongo esté instalado: `pip install pymongo`
3. Ejecuta el script de prueba: `python test_import.py`

### Error de conexión a MongoDB
Verifica que MongoDB esté ejecutándose en localhost:27017

### Error de permisos en C:\Backup_Mongo
Asegúrate de tener permisos de escritura en C:\Backup_Mongo
