from pymongo import MongoClient
import csv
import json
import xml.etree.ElementTree as ET
from datetime import datetime
import os

# Conexión a MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['BD_GrupoAlumno']
col_grupos = db['Grupo']
col_alumnos = db['Alumno']

def crear_grupo(cveGru, nomGru):
    """Crear un nuevo grupo"""
    if not cveGru or not nomGru:
        raise ValueError("La clave y el nombre son obligatorios")
    
    if col_grupos.find_one({"cveGru": cveGru}):
        raise ValueError(f"Ya existe un grupo con la clave {cveGru}")
    
    grupo = {
        "_id": cveGru,
        "cveGru": cveGru,
        "nomGru": nomGru
    }
    col_grupos.insert_one(grupo)
    return grupo

def editar_grupo(cveGru, nomGru):
    """Editar un grupo existente"""
    if not cveGru or not nomGru:
        raise ValueError("La clave y el nombre son obligatorios")
    
    resultado = col_grupos.update_one(
        {"cveGru": cveGru},
        {"$set": {"nomGru": nomGru}}
    )
    
    if resultado.matched_count == 0:
        raise ValueError(f"No se encontró el grupo con clave {cveGru}")
    
    return True

def eliminar_grupo(cveGru):
    """Eliminar un grupo y sus alumnos asociados"""
    if not cveGru:
        raise ValueError("La clave del grupo es obligatoria")
    
    # Eliminar alumnos asociados
    col_alumnos.delete_many({"cveGru": cveGru})
    
    # Eliminar grupo
    resultado = col_grupos.delete_one({"cveGru": cveGru})
    
    if resultado.deleted_count == 0:
        raise ValueError(f"No se encontró el grupo con clave {cveGru}")
    
    return True

def buscar_grupos(cveGru=None, nomGru=None):
    """Buscar grupos por clave y/o nombre"""
    filtro = {}
    
    if cveGru:
        filtro["cveGru"] = {"$regex": cveGru, "$options": "i"}
    
    if nomGru:
        filtro["nomGru"] = {"$regex": nomGru, "$options": "i"}
    
    grupos = list(col_grupos.find(filtro))
    return grupos

def listar_todos_grupos():
    """Listar todos los grupos"""
    return list(col_grupos.find())

def exportar_csv(ruta_archivo):
    """Exportar grupos a CSV"""
    grupos = listar_todos_grupos()
    
    if not grupos:
        raise ValueError("No hay grupos para exportar")
    
    with open(ruta_archivo, 'w', newline='', encoding='utf-8') as archivo:
        campos = ['cveGru', 'nomGru']
        writer = csv.DictWriter(archivo, fieldnames=campos)
        writer.writeheader()
        
        for grupo in grupos:
            writer.writerow({
                'cveGru': grupo['cveGru'],
                'nomGru': grupo['nomGru']
            })
    
    return True

def importar_csv(ruta_archivo):
    """Importar grupos desde CSV"""
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        reader = csv.DictReader(archivo)
        contador = 0
        
        for fila in reader:
            try:
                crear_grupo(fila['cveGru'], fila['nomGru'])
                contador += 1
            except ValueError:
                # Si ya existe, actualizar
                editar_grupo(fila['cveGru'], fila['nomGru'])
                contador += 1
    
    return contador

def exportar_json(ruta_archivo):
    """Exportar grupos a JSON"""
    grupos = listar_todos_grupos()
    
    if not grupos:
        raise ValueError("No hay grupos para exportar")
    
    # Convertir ObjectId a string
    for grupo in grupos:
        grupo['_id'] = str(grupo['_id'])
    
    with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
        json.dump(grupos, archivo, indent=2, ensure_ascii=False)
    
    return True

def importar_json(ruta_archivo):
    """Importar grupos desde JSON"""
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        grupos = json.load(archivo)
        contador = 0
        
        for grupo in grupos:
            try:
                crear_grupo(grupo['cveGru'], grupo['nomGru'])
                contador += 1
            except ValueError:
                # Si ya existe, actualizar
                editar_grupo(grupo['cveGru'], grupo['nomGru'])
                contador += 1
    
    return contador

def exportar_xml(ruta_archivo):
    """Exportar grupos a XML"""
    grupos = listar_todos_grupos()
    
    if not grupos:
        raise ValueError("No hay grupos para exportar")
    
    root = ET.Element("Grupos")
    
    for grupo in grupos:
        grupo_elem = ET.SubElement(root, "Grupo")
        ET.SubElement(grupo_elem, "cveGru").text = grupo['cveGru']
        ET.SubElement(grupo_elem, "nomGru").text = grupo['nomGru']
    
    tree = ET.ElementTree(root)
    tree.write(ruta_archivo, encoding='utf-8', xml_declaration=True)
    
    return True

def importar_xml(ruta_archivo):
    """Importar grupos desde XML"""
    tree = ET.parse(ruta_archivo)
    root = tree.getroot()
    contador = 0
    
    for grupo_elem in root.findall('Grupo'):
        cveGru = grupo_elem.find('cveGru').text
        nomGru = grupo_elem.find('nomGru').text
        
        try:
            crear_grupo(cveGru, nomGru)
            contador += 1
        except ValueError:
            # Si ya existe, actualizar
            editar_grupo(cveGru, nomGru)
            contador += 1
    
    return contador

def generar_backup():
    """Generar backup de grupos en C:\\Backup_Mongo"""
    backup_dir = r"C:\Backup_Mongo"
    
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archivo_backup = os.path.join(backup_dir, f"backup_grupos_{timestamp}.json")
    
    grupos = listar_todos_grupos()
    
    # Convertir ObjectId a string
    for grupo in grupos:
        grupo['_id'] = str(grupo['_id'])
    
    with open(archivo_backup, 'w', encoding='utf-8') as archivo:
        json.dump(grupos, archivo, indent=2, ensure_ascii=False)
    
    return archivo_backup

def eliminar_todos_grupos():
    """Eliminar todos los grupos y sus alumnos asociados"""
    # Eliminar todos los alumnos
    col_alumnos.delete_many({})
    
    # Eliminar todos los grupos
    resultado = col_grupos.delete_many({})
    
    return resultado.deleted_count

def restaurar_grupos(ruta_archivo):
    """Restaurar grupos desde un archivo de backup"""
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        grupos = json.load(archivo)
        contador = 0
        
        for grupo in grupos:
            try:
                crear_grupo(grupo['cveGru'], grupo['nomGru'])
                contador += 1
            except ValueError:
                # Si ya existe, actualizar
                editar_grupo(grupo['cveGru'], grupo['nomGru'])
                contador += 1
    
    return contador
