from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_GrupoAlumno = conexion["BD_GrupoAlumno"]
Alumnos = BD_GrupoAlumno["Alumno"]

cveAlu = input("Ingrese la clave del alumno a buscar: ")

for alumno in Alumnos.find({"cveAlu":cveAlu}):
    print(alumno)
