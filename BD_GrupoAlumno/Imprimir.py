from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_GrupoAlumno = conexion["BD_GrupoAlumno"]
Grupo = BD_GrupoAlumno["Grupo"]
Alumno = BD_GrupoAlumno["Alumno"]

print("=== Lista de Grupos ===")
for doc in Grupo.find():
    print(doc)

print("\n=== Lista de Alumnos ===")
for doc in Alumno.find():
    print(doc)
