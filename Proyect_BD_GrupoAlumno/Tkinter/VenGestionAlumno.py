import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sys
import os

ruta_funciones = os.path.abspath(r'C:\PythonG1\Proyect_BD_GrupoAlumno\python')
if ruta_funciones not in sys.path:
    sys.path.insert(0, ruta_funciones)

try:
    from Alumno.funciones_alumno import *
except ImportError:
    sys.path.insert(0, os.path.abspath(r'C:\PythonG1\Proyect_BD_GrupoAlumno\python\Alumno'))
    from funciones_alumno import *

class VentanaAlumno:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Gestión de Alumnos")
        self.ventana.geometry("1000x650")
        self.ventana.resizable(0, 0)
        
        self.crear_interfaz()
        self.actualizar_tabla()
    
    def crear_interfaz(self):
        frame_superior = tk.Frame(self.ventana)
        frame_superior.pack(pady=10, padx=10, fill=tk.X)
        
        tk.Label(frame_superior, text="Clave del Alumno:", font=("Arial", 11, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.txt_cveAlu = tk.Entry(frame_superior, width=20, font=("Arial", 11))
        self.txt_cveAlu.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(frame_superior, text="Nombre del Alumno:", font=("Arial", 11, "bold")).grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.txt_nomAlu = tk.Entry(frame_superior, width=20, font=("Arial", 11))
        self.txt_nomAlu.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(frame_superior, text="Edad del Alumno:", font=("Arial", 11, "bold")).grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
        self.txt_edaAlu = tk.Entry(frame_superior, width=20, font=("Arial", 11))
        self.txt_edaAlu.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(frame_superior, text="Clave del Grupo:", font=("Arial", 11, "bold")).grid(row=3, column=0, padx=5, pady=5, sticky=tk.W)
        self.cmb_cveGru = ttk.Combobox(frame_superior, width=18, font=("Arial", 11), state="readonly")
        self.cmb_cveGru.grid(row=3, column=1, padx=5, pady=5)
        self.cargar_grupos()
        
        frame_botones_crud = tk.Frame(frame_superior)
        frame_botones_crud.grid(row=0, column=2, rowspan=4, padx=20)
        
        tk.Button(frame_botones_crud, text="Crear", font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", width=12, command=self.crear_alumno).pack(pady=2)
        tk.Button(frame_botones_crud, text="Editar", font=("Arial", 10, "bold"), bg="#2196F3", fg="white", width=12, command=self.editar_alumno).pack(pady=2)
        tk.Button(frame_botones_crud, text="Eliminar", font=("Arial", 10, "bold"), bg="#f44336", fg="white", width=12, command=self.eliminar_alumno).pack(pady=2)
        tk.Button(frame_botones_crud, text="Buscar", font=("Arial", 10, "bold"), bg="#FF9800", fg="white", width=12, command=self.buscar_alumnos).pack(pady=2)
        tk.Button(frame_botones_crud, text="Limpiar", font=("Arial", 10, "bold"), bg="#9E9E9E", fg="white", width=12, command=self.limpiar_campos).pack(pady=2)
        
        frame_importar_exportar = tk.LabelFrame(self.ventana, text="Importar / Exportar", font=("Arial", 11, "bold"))
        frame_importar_exportar.pack(pady=10, padx=10, fill=tk.X)
        
        frame_exportar = tk.Frame(frame_importar_exportar)
        frame_exportar.pack(side=tk.LEFT, padx=10, pady=5)
        
        tk.Label(frame_exportar, text="Exportar:", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_exportar, text="CSV", font=("Arial", 9), bg="#8BC34A", fg="white", width=8, command=lambda: self.exportar('csv')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_exportar, text="JSON", font=("Arial", 9), bg="#8BC34A", fg="white", width=8, command=lambda: self.exportar('json')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_exportar, text="XML", font=("Arial", 9), bg="#8BC34A", fg="white", width=8, command=lambda: self.exportar('xml')).pack(side=tk.LEFT, padx=2)
        
        frame_importar = tk.Frame(frame_importar_exportar)
        frame_importar.pack(side=tk.LEFT, padx=10, pady=5)
        
        tk.Label(frame_importar, text="Importar:", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_importar, text="CSV", font=("Arial", 9), bg="#03A9F4", fg="white", width=8, command=lambda: self.importar('csv')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_importar, text="JSON", font=("Arial", 9), bg="#03A9F4", fg="white", width=8, command=lambda: self.importar('json')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_importar, text="XML", font=("Arial", 9), bg="#03A9F4", fg="white", width=8, command=lambda: self.importar('xml')).pack(side=tk.LEFT, padx=2)
        
        frame_operaciones = tk.LabelFrame(self.ventana, text="Operaciones Especiales", font=("Arial", 11, "bold"))
        frame_operaciones.pack(pady=10, padx=10, fill=tk.X)
        
        tk.Button(frame_operaciones, text="Generar Backup", font=("Arial", 10, "bold"), bg="#9C27B0", fg="white", width=15, command=self.generar_backup).pack(side=tk.LEFT, padx=10, pady=5)
        tk.Button(frame_operaciones, text="Restaurar Alumnos", font=("Arial", 10, "bold"), bg="#673AB7", fg="white", width=15, command=self.restaurar_alumnos).pack(side=tk.LEFT, padx=10, pady=5)
        tk.Button(frame_operaciones, text="Eliminar Todos", font=("Arial", 10, "bold"), bg="#D32F2F", fg="white", width=15, command=self.eliminar_todos).pack(side=tk.LEFT, padx=10, pady=5)
        
        frame_tabla = tk.Frame(self.ventana)
        frame_tabla.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(frame_tabla)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.tabla = ttk.Treeview(frame_tabla, columns=("Clave", "Nombre", "Edad", "Grupo"), show="headings", yscrollcommand=scrollbar.set)
        self.tabla.heading("Clave", text="Clave del Alumno")
        self.tabla.heading("Nombre", text="Nombre del Alumno")
        self.tabla.heading("Edad", text="Edad")
        self.tabla.heading("Grupo", text="Clave del Grupo")
        self.tabla.column("Clave", width=150, anchor=tk.CENTER)
        self.tabla.column("Nombre", width=300, anchor=tk.W)
        self.tabla.column("Edad", width=100, anchor=tk.CENTER)
        self.tabla.column("Grupo", width=150, anchor=tk.CENTER)
        self.tabla.pack(fill=tk.BOTH, expand=True)
        
        scrollbar.config(command=self.tabla.yview)
        
        self.tabla.bind('<<TreeviewSelect>>', self.seleccionar_alumno)
    
    def cargar_grupos(self):
        try:
            grupos = listar_grupos_disponibles()
            self.cmb_cveGru['values'] = grupos
        except Exception as e:
            self.mostrar_error("Error", f"Error al cargar grupos: {str(e)}")
    
    def mostrar_error(self, titulo, mensaje):
        ventana_error = tk.Toplevel(self.ventana)
        ventana_error.title(titulo)
        ventana_error.geometry("400x150")
        ventana_error.resizable(0, 0)
        ventana_error.grab_set()
        
        tk.Label(ventana_error, text=titulo, font=("Arial", 14, "bold"), fg="red").pack(pady=10)
        tk.Label(ventana_error, text=mensaje, font=("Arial", 11), wraplength=350).pack(pady=10)
        tk.Button(ventana_error, text="Aceptar", font=("Arial", 10, "bold"), bg="#f44336", fg="white", width=10, command=ventana_error.destroy).pack(pady=10)
    
    def mostrar_exito(self, titulo, mensaje):
        ventana_exito = tk.Toplevel(self.ventana)
        ventana_exito.title(titulo)
        ventana_exito.geometry("400x150")
        ventana_exito.resizable(0, 0)
        ventana_exito.grab_set()
        
        tk.Label(ventana_exito, text=titulo, font=("Arial", 14, "bold"), fg="green").pack(pady=10)
        tk.Label(ventana_exito, text=mensaje, font=("Arial", 11), wraplength=350).pack(pady=10)
        tk.Button(ventana_exito, text="Aceptar", font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", width=10, command=ventana_exito.destroy).pack(pady=10)
    
    def limpiar_campos(self):
        self.txt_cveAlu.delete(0, tk.END)
        self.txt_nomAlu.delete(0, tk.END)
        self.txt_edaAlu.delete(0, tk.END)
        self.cmb_cveGru.set('')
        self.actualizar_tabla()
    
    def actualizar_tabla(self, alumnos=None):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        if alumnos is None:
            try:
                alumnos = listar_todos_alumnos()
            except Exception as e:
                self.mostrar_error("Error", f"Error al cargar alumnos: {str(e)}")
                return
        
        for alumno in alumnos:
            self.tabla.insert("", tk.END, values=(alumno['cveAlu'], alumno['nomAlu'], alumno['edaAlu'], alumno['cveGru']))
    
    def seleccionar_alumno(self, event):
        seleccion = self.tabla.selection()
        if seleccion:
            item = self.tabla.item(seleccion[0])
            valores = item['values']
            
            self.txt_cveAlu.delete(0, tk.END)
            self.txt_cveAlu.insert(0, valores[0])
            
            self.txt_nomAlu.delete(0, tk.END)
            self.txt_nomAlu.insert(0, valores[1])
            
            self.txt_edaAlu.delete(0, tk.END)
            self.txt_edaAlu.insert(0, valores[2])
            
            self.cmb_cveGru.set(valores[3])
    
    def crear_alumno(self):
        cveAlu = self.txt_cveAlu.get().strip()
        nomAlu = self.txt_nomAlu.get().strip()
        edaAlu = self.txt_edaAlu.get().strip()
        cveGru = self.cmb_cveGru.get().strip()
        
        try:
            crear_alumno(cveAlu, nomAlu, edaAlu, cveGru)
            self.mostrar_exito("Éxito", f"Alumno '{nomAlu}' creado correctamente")
            self.limpiar_campos()
        except ValueError as e:
            self.mostrar_error("Error", str(e))
        except Exception as e:
            self.mostrar_error("Error", f"Error al crear alumno: {str(e)}")
    
    def editar_alumno(self):
        cveAlu = self.txt_cveAlu.get().strip()
        nomAlu = self.txt_nomAlu.get().strip()
        edaAlu = self.txt_edaAlu.get().strip()
        cveGru = self.cmb_cveGru.get().strip()
        
        try:
            editar_alumno(cveAlu, nomAlu, edaAlu, cveGru)
            self.mostrar_exito("Éxito", f"Alumno '{cveAlu}' editado correctamente")
            self.actualizar_tabla()
        except ValueError as e:
            self.mostrar_error("Error", str(e))
        except Exception as e:
            self.mostrar_error("Error", f"Error al editar alumno: {str(e)}")
    
    def eliminar_alumno(self):
        cveAlu = self.txt_cveAlu.get().strip()
        
        if not cveAlu:
            self.mostrar_error("Error", "Debe seleccionar o ingresar una clave de alumno")
            return
        
        ventana_confirmar = tk.Toplevel(self.ventana)
        ventana_confirmar.title("Confirmar Eliminación")
        ventana_confirmar.geometry("400x150")
        ventana_confirmar.resizable(0, 0)
        ventana_confirmar.grab_set()
        
        tk.Label(ventana_confirmar, text="¿Está seguro?", font=("Arial", 14, "bold"), fg="red").pack(pady=10)
        tk.Label(ventana_confirmar, text=f"Se eliminará el alumno '{cveAlu}'", font=("Arial", 10), wraplength=350).pack(pady=10)
        
        frame_botones = tk.Frame(ventana_confirmar)
        frame_botones.pack(pady=10)
        
        def confirmar():
            try:
                eliminar_alumno(cveAlu)
                ventana_confirmar.destroy()
                self.mostrar_exito("Éxito", f"Alumno '{cveAlu}' eliminado correctamente")
                self.limpiar_campos()
            except ValueError as e:
                ventana_confirmar.destroy()
                self.mostrar_error("Error", str(e))
            except Exception as e:
                ventana_confirmar.destroy()
                self.mostrar_error("Error", f"Error al eliminar alumno: {str(e)}")
        
        tk.Button(frame_botones, text="Sí", font=("Arial", 10, "bold"), bg="#f44336", fg="white", width=10, command=confirmar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="No", font=("Arial", 10, "bold"), bg="#9E9E9E", fg="white", width=10, command=ventana_confirmar.destroy).pack(side=tk.LEFT, padx=5)
    
    def buscar_alumnos(self):
        cveAlu = self.txt_cveAlu.get().strip()
        nomAlu = self.txt_nomAlu.get().strip()
        edaAlu = self.txt_edaAlu.get().strip()
        cveGru = self.cmb_cveGru.get().strip()
        
        try:
            alumnos = buscar_alumnos(
                cveAlu if cveAlu else None,
                nomAlu if nomAlu else None,
                edaAlu if edaAlu else None,
                cveGru if cveGru else None
            )
            self.actualizar_tabla(alumnos)
            
            if not alumnos:
                self.mostrar_error("Sin Resultados", "No se encontraron alumnos con los criterios especificados")
        except Exception as e:
            self.mostrar_error("Error", f"Error al buscar alumnos: {str(e)}")
    
    def exportar(self, tipo):
        extensiones = {
            'csv': [('CSV files', '*.csv')],
            'json': [('JSON files', '*.json')],
            'xml': [('XML files', '*.xml')]
        }
        
        ruta_archivo = filedialog.asksaveasfilename(
            defaultextension=f".{tipo}",
            filetypes=extensiones[tipo],
            title=f"Exportar a {tipo.upper()}"
        )
        
        if ruta_archivo:
            try:
                if tipo == 'csv':
                    exportar_csv(ruta_archivo)
                elif tipo == 'json':
                    exportar_json(ruta_archivo)
                elif tipo == 'xml':
                    exportar_xml(ruta_archivo)
                
                self.mostrar_exito("Éxito", f"Alumnos exportados correctamente a {tipo.upper()}")
            except ValueError as e:
                self.mostrar_error("Error", str(e))
            except Exception as e:
                self.mostrar_error("Error", f"Error al exportar: {str(e)}")
    
    def importar(self, tipo):
        extensiones = {
            'csv': [('CSV files', '*.csv')],
            'json': [('JSON files', '*.json')],
            'xml': [('XML files', '*.xml')]
        }
        
        ruta_archivo = filedialog.askopenfilename(
            filetypes=extensiones[tipo],
            title=f"Importar desde {tipo.upper()}"
        )
        
        if ruta_archivo:
            try:
                if tipo == 'csv':
                    contador = importar_csv(ruta_archivo)
                elif tipo == 'json':
                    contador = importar_json(ruta_archivo)
                elif tipo == 'xml':
                    contador = importar_xml(ruta_archivo)
                
                self.mostrar_exito("Éxito", f"{contador} alumnos importados correctamente desde {tipo.upper()}")
                self.actualizar_tabla()
                self.cargar_grupos()
            except Exception as e:
                self.mostrar_error("Error", f"Error al importar: {str(e)}")
    
    def generar_backup(self):
        try:
            archivo_backup = generar_backup()
            self.mostrar_exito("Éxito", f"Backup generado correctamente:\n{archivo_backup}")
        except Exception as e:
            self.mostrar_error("Error", f"Error al generar backup: {str(e)}")
    
    def restaurar_alumnos(self):
        ruta_archivo = filedialog.askopenfilename(
            initialdir=r"C:\Backup_Mongo",
            filetypes=[('JSON files', '*.json')],
            title="Seleccionar archivo de backup"
        )
        
        if ruta_archivo:
            try:
                contador = restaurar_alumnos(ruta_archivo)
                self.mostrar_exito("Éxito", f"{contador} alumnos restaurados correctamente")
                self.actualizar_tabla()
            except Exception as e:
                self.mostrar_error("Error", f"Error al restaurar alumnos: {str(e)}")
    
    def eliminar_todos(self):
        # Ventana de confirmación
        ventana_confirmar = tk.Toplevel(self.ventana)
        ventana_confirmar.title("Confirmar Eliminación Total")
        ventana_confirmar.geometry("450x150")
        ventana_confirmar.resizable(0, 0)
        ventana_confirmar.grab_set()
        
        tk.Label(ventana_confirmar, text="¡ADVERTENCIA!", font=("Arial", 14, "bold"), fg="red").pack(pady=10)
        tk.Label(ventana_confirmar, text="Se eliminarán TODOS los alumnos.\n¿Está seguro?", font=("Arial", 10), wraplength=400).pack(pady=10)
        
        frame_botones = tk.Frame(ventana_confirmar)
        frame_botones.pack(pady=10)
        
        def confirmar():
            try:
                cantidad = eliminar_todos_alumnos()
                ventana_confirmar.destroy()
                self.mostrar_exito("Éxito", f"{cantidad} alumnos eliminados correctamente")
                self.limpiar_campos()
            except Exception as e:
                ventana_confirmar.destroy()
                self.mostrar_error("Error", f"Error al eliminar alumnos: {str(e)}")
        
        tk.Button(frame_botones, text="Sí, eliminar todo", font=("Arial", 10, "bold"), bg="#D32F2F", fg="white", width=15, command=confirmar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Cancelar", font=("Arial", 10, "bold"), bg="#9E9E9E", fg="white", width=15, command=ventana_confirmar.destroy).pack(side=tk.LEFT, padx=5)
    
    def ejecutar(self):
        self.ventana.mainloop()

if __name__ == "__main__":
    app = VentanaAlumno()
    app.ejecutar()
