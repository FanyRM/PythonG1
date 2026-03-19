import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sys
import os

# Agregar la ruta de las funciones
ruta_funciones = os.path.abspath(r'C:\PythonG1\Proyect_BD_GrupoAlumno\python')
if ruta_funciones not in sys.path:
    sys.path.insert(0, ruta_funciones)

try:
    from Grupo.funciones_grupo import *
except ImportError:
    # Intento alternativo
    sys.path.insert(0, os.path.abspath(r'C:\PythonG1\Proyect_BD_GrupoAlumno\python\Grupo'))
    from funciones_grupo import *

class VentanaGrupo:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Gestión de Grupos")
        self.ventana.geometry("900x600")
        self.ventana.resizable(0, 0)
        
        self.crear_interfaz()
        self.actualizar_tabla()
    
    def crear_interfaz(self):
        # Frame superior - Búsqueda y entradas
        frame_superior = tk.Frame(self.ventana)
        frame_superior.pack(pady=10, padx=10, fill=tk.X)
        
        # Clave del Grupo
        tk.Label(frame_superior, text="Clave del Grupo:", font=("Arial", 11, "bold")).grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.txt_cveGru = tk.Entry(frame_superior, width=20, font=("Arial", 11))
        self.txt_cveGru.grid(row=0, column=1, padx=5, pady=5)
        
        # Nombre del Grupo
        tk.Label(frame_superior, text="Nombre del Grupo:", font=("Arial", 11, "bold")).grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.txt_nomGru = tk.Entry(frame_superior, width=20, font=("Arial", 11))
        self.txt_nomGru.grid(row=1, column=1, padx=5, pady=5)
        
        # Frame de botones CRUD
        frame_botones_crud = tk.Frame(frame_superior)
        frame_botones_crud.grid(row=0, column=2, rowspan=2, padx=20)
        
        tk.Button(frame_botones_crud, text="Crear", font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", width=12, command=self.crear_grupo).pack(pady=2)
        tk.Button(frame_botones_crud, text="Editar", font=("Arial", 10, "bold"), bg="#2196F3", fg="white", width=12, command=self.editar_grupo).pack(pady=2)
        tk.Button(frame_botones_crud, text="Eliminar", font=("Arial", 10, "bold"), bg="#f44336", fg="white", width=12, command=self.eliminar_grupo).pack(pady=2)
        tk.Button(frame_botones_crud, text="Buscar", font=("Arial", 10, "bold"), bg="#FF9800", fg="white", width=12, command=self.buscar_grupos).pack(pady=2)
        tk.Button(frame_botones_crud, text="Limpiar", font=("Arial", 10, "bold"), bg="#9E9E9E", fg="white", width=12, command=self.limpiar_campos).pack(pady=2)
        
        # Frame de importar/exportar
        frame_importar_exportar = tk.LabelFrame(self.ventana, text="Importar / Exportar", font=("Arial", 11, "bold"))
        frame_importar_exportar.pack(pady=10, padx=10, fill=tk.X)
        
        # Botones de exportar
        frame_exportar = tk.Frame(frame_importar_exportar)
        frame_exportar.pack(side=tk.LEFT, padx=10, pady=5)
        
        tk.Label(frame_exportar, text="Exportar:", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_exportar, text="CSV", font=("Arial", 9), bg="#8BC34A", fg="white", width=8, command=lambda: self.exportar('csv')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_exportar, text="JSON", font=("Arial", 9), bg="#8BC34A", fg="white", width=8, command=lambda: self.exportar('json')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_exportar, text="XML", font=("Arial", 9), bg="#8BC34A", fg="white", width=8, command=lambda: self.exportar('xml')).pack(side=tk.LEFT, padx=2)
        
        # Botones de importar
        frame_importar = tk.Frame(frame_importar_exportar)
        frame_importar.pack(side=tk.LEFT, padx=10, pady=5)
        
        tk.Label(frame_importar, text="Importar:", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_importar, text="CSV", font=("Arial", 9), bg="#03A9F4", fg="white", width=8, command=lambda: self.importar('csv')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_importar, text="JSON", font=("Arial", 9), bg="#03A9F4", fg="white", width=8, command=lambda: self.importar('json')).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_importar, text="XML", font=("Arial", 9), bg="#03A9F4", fg="white", width=8, command=lambda: self.importar('xml')).pack(side=tk.LEFT, padx=2)
        
        # Frame de operaciones especiales
        frame_operaciones = tk.LabelFrame(self.ventana, text="Operaciones Especiales", font=("Arial", 11, "bold"))
        frame_operaciones.pack(pady=10, padx=10, fill=tk.X)
        
        tk.Button(frame_operaciones, text="Generar Backup", font=("Arial", 10, "bold"), bg="#9C27B0", fg="white", width=15, command=self.generar_backup).pack(side=tk.LEFT, padx=10, pady=5)
        tk.Button(frame_operaciones, text="Restaurar Grupos", font=("Arial", 10, "bold"), bg="#673AB7", fg="white", width=15, command=self.restaurar_grupos).pack(side=tk.LEFT, padx=10, pady=5)
        tk.Button(frame_operaciones, text="Eliminar Todos", font=("Arial", 10, "bold"), bg="#D32F2F", fg="white", width=15, command=self.eliminar_todos).pack(side=tk.LEFT, padx=10, pady=5)
        
        # Tabla de grupos
        frame_tabla = tk.Frame(self.ventana)
        frame_tabla.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = tk.Scrollbar(frame_tabla)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview
        self.tabla = ttk.Treeview(frame_tabla, columns=("Clave", "Nombre"), show="headings", yscrollcommand=scrollbar.set)
        self.tabla.heading("Clave", text="Clave del Grupo")
        self.tabla.heading("Nombre", text="Nombre del Grupo")
        self.tabla.column("Clave", width=200, anchor=tk.CENTER)
        self.tabla.column("Nombre", width=400, anchor=tk.W)
        self.tabla.pack(fill=tk.BOTH, expand=True)
        
        scrollbar.config(command=self.tabla.yview)
        
        # Evento de selección en la tabla
        self.tabla.bind('<<TreeviewSelect>>', self.seleccionar_grupo)
    
    def mostrar_error(self, titulo, mensaje):
        """Mostrar ventana de error"""
        ventana_error = tk.Toplevel(self.ventana)
        ventana_error.title(titulo)
        ventana_error.geometry("400x150")
        ventana_error.resizable(0, 0)
        ventana_error.grab_set()
        
        tk.Label(ventana_error, text=titulo, font=("Arial", 14, "bold"), fg="red").pack(pady=10)
        tk.Label(ventana_error, text=mensaje, font=("Arial", 11), wraplength=350).pack(pady=10)
        tk.Button(ventana_error, text="Aceptar", font=("Arial", 10, "bold"), bg="#f44336", fg="white", width=10, command=ventana_error.destroy).pack(pady=10)
    
    def mostrar_exito(self, titulo, mensaje):
        """Mostrar ventana de éxito"""
        ventana_exito = tk.Toplevel(self.ventana)
        ventana_exito.title(titulo)
        ventana_exito.geometry("400x150")
        ventana_exito.resizable(0, 0)
        ventana_exito.grab_set()
        
        tk.Label(ventana_exito, text=titulo, font=("Arial", 14, "bold"), fg="green").pack(pady=10)
        tk.Label(ventana_exito, text=mensaje, font=("Arial", 11), wraplength=350).pack(pady=10)
        tk.Button(ventana_exito, text="Aceptar", font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", width=10, command=ventana_exito.destroy).pack(pady=10)
    
    def limpiar_campos(self):
        """Limpiar los campos de entrada"""
        self.txt_cveGru.delete(0, tk.END)
        self.txt_nomGru.delete(0, tk.END)
        self.actualizar_tabla()
    
    def actualizar_tabla(self, grupos=None):
        """Actualizar la tabla de grupos"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Obtener grupos
        if grupos is None:
            try:
                grupos = listar_todos_grupos()
            except Exception as e:
                self.mostrar_error("Error", f"Error al cargar grupos: {str(e)}")
                return
        
        # Insertar grupos en la tabla
        for grupo in grupos:
            self.tabla.insert("", tk.END, values=(grupo['cveGru'], grupo['nomGru']))
    
    def seleccionar_grupo(self, event):
        """Cargar datos del grupo seleccionado en los campos"""
        seleccion = self.tabla.selection()
        if seleccion:
            item = self.tabla.item(seleccion[0])
            valores = item['values']
            
            self.txt_cveGru.delete(0, tk.END)
            self.txt_cveGru.insert(0, valores[0])
            
            self.txt_nomGru.delete(0, tk.END)
            self.txt_nomGru.insert(0, valores[1])
    
    def crear_grupo(self):
        """Crear un nuevo grupo"""
        cveGru = self.txt_cveGru.get().strip()
        nomGru = self.txt_nomGru.get().strip()
        
        try:
            crear_grupo(cveGru, nomGru)
            self.mostrar_exito("Éxito", f"Grupo '{nomGru}' creado correctamente")
            self.limpiar_campos()
        except ValueError as e:
            self.mostrar_error("Error", str(e))
        except Exception as e:
            self.mostrar_error("Error", f"Error al crear grupo: {str(e)}")
    
    def editar_grupo(self):
        """Editar un grupo existente"""
        cveGru = self.txt_cveGru.get().strip()
        nomGru = self.txt_nomGru.get().strip()
        
        try:
            editar_grupo(cveGru, nomGru)
            self.mostrar_exito("Éxito", f"Grupo '{cveGru}' editado correctamente")
            self.actualizar_tabla()
        except ValueError as e:
            self.mostrar_error("Error", str(e))
        except Exception as e:
            self.mostrar_error("Error", f"Error al editar grupo: {str(e)}")
    
    def eliminar_grupo(self):
        """Eliminar un grupo"""
        cveGru = self.txt_cveGru.get().strip()
        
        if not cveGru:
            self.mostrar_error("Error", "Debe seleccionar o ingresar una clave de grupo")
            return
        
        # Ventana de confirmación
        ventana_confirmar = tk.Toplevel(self.ventana)
        ventana_confirmar.title("Confirmar Eliminación")
        ventana_confirmar.geometry("400x150")
        ventana_confirmar.resizable(0, 0)
        ventana_confirmar.grab_set()
        
        tk.Label(ventana_confirmar, text="¿Está seguro?", font=("Arial", 14, "bold"), fg="red").pack(pady=10)
        tk.Label(ventana_confirmar, text=f"Se eliminará el grupo '{cveGru}' y todos sus alumnos asociados", font=("Arial", 10), wraplength=350).pack(pady=10)
        
        frame_botones = tk.Frame(ventana_confirmar)
        frame_botones.pack(pady=10)
        
        def confirmar():
            try:
                eliminar_grupo(cveGru)
                ventana_confirmar.destroy()
                self.mostrar_exito("Éxito", f"Grupo '{cveGru}' eliminado correctamente")
                self.limpiar_campos()
            except ValueError as e:
                ventana_confirmar.destroy()
                self.mostrar_error("Error", str(e))
            except Exception as e:
                ventana_confirmar.destroy()
                self.mostrar_error("Error", f"Error al eliminar grupo: {str(e)}")
        
        tk.Button(frame_botones, text="Sí", font=("Arial", 10, "bold"), bg="#f44336", fg="white", width=10, command=confirmar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="No", font=("Arial", 10, "bold"), bg="#9E9E9E", fg="white", width=10, command=ventana_confirmar.destroy).pack(side=tk.LEFT, padx=5)
    
    def buscar_grupos(self):
        """Buscar grupos por clave y/o nombre"""
        cveGru = self.txt_cveGru.get().strip()
        nomGru = self.txt_nomGru.get().strip()
        
        try:
            grupos = buscar_grupos(cveGru if cveGru else None, nomGru if nomGru else None)
            self.actualizar_tabla(grupos)
            
            if not grupos:
                self.mostrar_error("Sin Resultados", "No se encontraron grupos con los criterios especificados")
        except Exception as e:
            self.mostrar_error("Error", f"Error al buscar grupos: {str(e)}")
    
    def exportar(self, tipo):
        """Exportar grupos"""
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
                
                self.mostrar_exito("Éxito", f"Grupos exportados correctamente a {tipo.upper()}")
            except ValueError as e:
                self.mostrar_error("Error", str(e))
            except Exception as e:
                self.mostrar_error("Error", f"Error al exportar: {str(e)}")
    
    def importar(self, tipo):
        """Importar grupos"""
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
                
                self.mostrar_exito("Éxito", f"{contador} grupos importados correctamente desde {tipo.upper()}")
                self.actualizar_tabla()
            except Exception as e:
                self.mostrar_error("Error", f"Error al importar: {str(e)}")
    
    def generar_backup(self):
        """Generar backup de grupos"""
        try:
            archivo_backup = generar_backup()
            self.mostrar_exito("Éxito", f"Backup generado correctamente:\n{archivo_backup}")
        except Exception as e:
            self.mostrar_error("Error", f"Error al generar backup: {str(e)}")
    
    def restaurar_grupos(self):
        """Restaurar grupos desde un backup"""
        ruta_archivo = filedialog.askopenfilename(
            initialdir=r"C:\Backup_Mongo",
            filetypes=[('JSON files', '*.json')],
            title="Seleccionar archivo de backup"
        )
        
        if ruta_archivo:
            try:
                contador = restaurar_grupos(ruta_archivo)
                self.mostrar_exito("Éxito", f"{contador} grupos restaurados correctamente")
                self.actualizar_tabla()
            except Exception as e:
                self.mostrar_error("Error", f"Error al restaurar grupos: {str(e)}")
    
    def eliminar_todos(self):
        """Eliminar todos los grupos"""
        # Ventana de confirmación
        ventana_confirmar = tk.Toplevel(self.ventana)
        ventana_confirmar.title("Confirmar Eliminación Total")
        ventana_confirmar.geometry("450x150")
        ventana_confirmar.resizable(0, 0)
        ventana_confirmar.grab_set()
        
        tk.Label(ventana_confirmar, text="¡ADVERTENCIA!", font=("Arial", 14, "bold"), fg="red").pack(pady=10)
        tk.Label(ventana_confirmar, text="Se eliminarán TODOS los grupos y TODOS los alumnos.\n¿Está seguro?", font=("Arial", 10), wraplength=400).pack(pady=10)
        
        frame_botones = tk.Frame(ventana_confirmar)
        frame_botones.pack(pady=10)
        
        def confirmar():
            try:
                cantidad = eliminar_todos_grupos()
                ventana_confirmar.destroy()
                self.mostrar_exito("Éxito", f"{cantidad} grupos eliminados correctamente")
                self.limpiar_campos()
            except Exception as e:
                ventana_confirmar.destroy()
                self.mostrar_error("Error", f"Error al eliminar grupos: {str(e)}")
        
        tk.Button(frame_botones, text="Sí, eliminar todo", font=("Arial", 10, "bold"), bg="#D32F2F", fg="white", width=15, command=confirmar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Cancelar", font=("Arial", 10, "bold"), bg="#9E9E9E", fg="white", width=15, command=ventana_confirmar.destroy).pack(side=tk.LEFT, padx=5)
    
    def ejecutar(self):
        """Ejecutar la ventana"""
        self.ventana.mainloop()

if __name__ == "__main__":
    app = VentanaGrupo()
    app.ejecutar()
