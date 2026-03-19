from pymongo import MongoClient as MC

conexion = MC("mongodb://localhost:27017/")
BD_GrupoAlumno = conexion["BD_GrupoAlumno"]
Alumno = BD_GrupoAlumno["Alumno"]

cveAlu = input("Ingrese la clave del alumno: ")
nomAlu = input("Ingrese el nombre del alumno: ")
edaAlu = int(input("Ingrese la edad del alumno: "))
cveGru = input("Ingrese la clave del grupo: ")

Alumno.insert_one({"cveAlu":cveAlu, "nomAlu":nomAlu, "edaAlu":edaAlu, "cveGru":cveGru})
print("Alumno Insertado")

print("Lista de Alumnos")
for doc in Alumno.find():
    print(doc)
