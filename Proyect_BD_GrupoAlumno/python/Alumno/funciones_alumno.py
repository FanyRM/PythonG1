from pymongo import MongoClient
import csv
import json
import xml.etree.ElementTree as ET
from datetime import datetime
import os

# Conexión a MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client['BD_GrupoAlumno']
col_alumnos = db['Alumno']
col_grupos = db['Grupo']

def crear_alumno(cveAlu, nomAlu, edaAlu, cveGru):
    """Crear un nuevo alumno"""
    if not cveAlu or not nomAlu or not edaAlu or not cveGru:
        raise ValueError("Todos los campos son obligatorios")
    
    try:
        clave = int(cveAlu)
        if clave <= 0:
            raise ValueError("La clave debe ser un número positivo")
    except ValueError:
        raise ValueError("La clave debe ser un número válido")
    
    # Verificar que el grupo existe
    if not col_grupos.find_one({"cveGru": cveGru}):
        raise ValueError(f"No existe el grupo con clave {cveGru}")
    
    if col_alumnos.find_one({"cveAlu": clave}):
        raise ValueError(f"Ya existe un alumno con la clave {clave}")
    
    try:
        edad = int(edaAlu)
        if edad <= 0:
            raise ValueError("La edad debe ser un número positivo")
    except ValueError:
        raise ValueError("La edad debe ser un número válido")
    
    alumno = {
        "cveAlu": clave,
        "nomAlu": nomAlu,
        "edaAlu": edad,
        "cveGru": cveGru
    }
    col_alumnos.insert_one(alumno)
    return alumno

def editar_alumno(cveAlu, nomAlu, edaAlu, cveGru):

    if not cveAlu or not nomAlu or not edaAlu or not cveGru:
        raise ValueError("Todos los campos son obligatorios")
    
    try:
        clave = int(cveAlu)
    except ValueError:
        raise ValueError("La clave debe ser un número válido")
    
    if not col_grupos.find_one({"cveGru": cveGru}):
        raise ValueError(f"No existe el grupo con clave {cveGru}")
    
    try:
        edad = int(edaAlu)
        if edad <= 0:
            raise ValueError("La edad debe ser un número positivo")
    except ValueError:
        raise ValueError("La edad debe ser un número válido")
    
    resultado = col_alumnos.update_one(
        {"cveAlu": clave},
        {"$set": {
            "nomAlu": nomAlu,
            "edaAlu": edad,
            "cveGru": cveGru
        }}
    )
    
    if resultado.matched_count == 0:
        raise ValueError(f"No se encontró el alumno con clave {clave}")
    
    return True

def eliminar_alumno(cveAlu):
    if not cveAlu:
        raise ValueError("La clave del alumno es obligatoria")
    
    try:
        clave = int(cveAlu)
    except ValueError:
        raise ValueError("La clave debe ser un número válido")
    
    resultado = col_alumnos.delete_one({"cveAlu": clave})
    
    if resultado.deleted_count == 0:
        raise ValueError(f"No se encontró el alumno con clave {clave}")
    
    return True

def buscar_alumnos(cveAlu=None, nomAlu=None, edaAlu=None, cveGru=None):
    filtro = {}
    
    if cveAlu:
        try:
            filtro["cveAlu"] = int(cveAlu)
        except ValueError:
            pass
    
    if nomAlu:
        filtro["nomAlu"] = {"$regex": nomAlu, "$options": "i"}
    
    if edaAlu:
        try:
            filtro["edaAlu"] = int(edaAlu)
        except ValueError:
            pass
    
    if cveGru:
        filtro["cveGru"] = {"$regex": cveGru, "$options": "i"}
    
    alumnos = list(col_alumnos.find(filtro))
    return alumnos

def listar_todos_alumnos():
    return list(col_alumnos.find())

def listar_grupos_disponibles():
    grupos = list(col_grupos.find())
    return [grupo['cveGru'] for grupo in grupos]

def exportar_csv(ruta_archivo):
    alumnos = listar_todos_alumnos()
    
    if not alumnos:
        raise ValueError("No hay alumnos para exportar")
    
    with open(ruta_archivo, 'w', newline='', encoding='utf-8') as archivo:
        campos = ['cveAlu', 'nomAlu', 'edaAlu', 'cveGru']
        writer = csv.DictWriter(archivo, fieldnames=campos)
        writer.writeheader()
        
        for alumno in alumnos:
            writer.writerow({
                'cveAlu': alumno['cveAlu'],
                'nomAlu': alumno['nomAlu'],
                'edaAlu': alumno['edaAlu'],
                'cveGru': alumno['cveGru']
            })
    
    return True

def importar_csv(ruta_archivo):
    """Importar alumnos desde CSV"""
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        reader = csv.DictReader(archivo)
        contador = 0
        
        for fila in reader:
            try:
                crear_alumno(int(fila['cveAlu']), fila['nomAlu'], fila['edaAlu'], fila['cveGru'])
                contador += 1
            except ValueError:
                # Si ya existe, actualizar
                try:
                    editar_alumno(int(fila['cveAlu']), fila['nomAlu'], fila['edaAlu'], fila['cveGru'])
                    contador += 1
                except:
                    pass
    
    return contador

def exportar_json(ruta_archivo):
    """Exportar alumnos a JSON"""
    alumnos = listar_todos_alumnos()
    
    if not alumnos:
        raise ValueError("No hay alumnos para exportar")
    
    # Convertir ObjectId a string
    for alumno in alumnos:
        alumno['_id'] = str(alumno['_id'])
    
    with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
        json.dump(alumnos, archivo, indent=2, ensure_ascii=False)
    
    return True

def importar_json(ruta_archivo):
    """Importar alumnos desde JSON"""
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        alumnos = json.load(archivo)
        contador = 0
        
        for alumno in alumnos:
            try:
                crear_alumno(int(alumno['cveAlu']), alumno['nomAlu'], alumno['edaAlu'], alumno['cveGru'])
                contador += 1
            except ValueError:
                # Si ya existe, actualizar
                try:
                    editar_alumno(int(alumno['cveAlu']), alumno['nomAlu'], alumno['edaAlu'], alumno['cveGru'])
                    contador += 1
                except:
                    pass
    
    return contador

def exportar_xml(ruta_archivo):
    """Exportar alumnos a XML"""
    alumnos = listar_todos_alumnos()
    
    if not alumnos:
        raise ValueError("No hay alumnos para exportar")
    
    root = ET.Element("Alumnos")
    
    for alumno in alumnos:
        alumno_elem = ET.SubElement(root, "Alumno")
        ET.SubElement(alumno_elem, "cveAlu").text = str(alumno['cveAlu'])
        ET.SubElement(alumno_elem, "nomAlu").text = alumno['nomAlu']
        ET.SubElement(alumno_elem, "edaAlu").text = str(alumno['edaAlu'])
        ET.SubElement(alumno_elem, "cveGru").text = alumno['cveGru']
    
    tree = ET.ElementTree(root)
    tree.write(ruta_archivo, encoding='utf-8', xml_declaration=True)
    
    return True

def importar_xml(ruta_archivo):
    """Importar alumnos desde XML"""
    tree = ET.parse(ruta_archivo)
    root = tree.getroot()
    contador = 0
    
    for alumno_elem in root.findall('Alumno'):
        cveAlu = int(alumno_elem.find('cveAlu').text)
        nomAlu = alumno_elem.find('nomAlu').text
        edaAlu = alumno_elem.find('edaAlu').text
        cveGru = alumno_elem.find('cveGru').text
        
        try:
            crear_alumno(cveAlu, nomAlu, edaAlu, cveGru)
            contador += 1
        except ValueError:
            # Si ya existe, actualizar
            try:
                editar_alumno(cveAlu, nomAlu, edaAlu, cveGru)
                contador += 1
            except:
                pass
    
    return contador

def generar_backup():
    """Generar backup de alumnos en C:\\Backup_Mongo"""
    backup_dir = r"C:\Backup_Mongo"
    
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archivo_backup = os.path.join(backup_dir, f"backup_alumnos_{timestamp}.json")
    
    alumnos = listar_todos_alumnos()
    
    # Convertir ObjectId a string
    for alumno in alumnos:
        alumno['_id'] = str(alumno['_id'])
    
    with open(archivo_backup, 'w', encoding='utf-8') as archivo:
        json.dump(alumnos, archivo, indent=2, ensure_ascii=False)
    
    return archivo_backup

def eliminar_todos_alumnos():
    """Eliminar todos los alumnos"""
    resultado = col_alumnos.delete_many({})
    return resultado.deleted_count

def restaurar_alumnos(ruta_archivo):
    """Restaurar alumnos desde un archivo de backup"""
    with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
        alumnos = json.load(archivo)
        contador = 0
        
        for alumno in alumnos:
            try:
                crear_alumno(int(alumno['cveAlu']), alumno['nomAlu'], alumno['edaAlu'], alumno['cveGru'])
                contador += 1
            except ValueError:
                # Si ya existe, actualizar
                try:
                    editar_alumno(int(alumno['cveAlu']), alumno['nomAlu'], alumno['edaAlu'], alumno['cveGru'])
                    contador += 1
                except:
                    pass
    
    return contador
