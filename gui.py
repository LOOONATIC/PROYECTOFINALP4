import tkinter as tk
from tkinter import ttk, messagebox
from controller import Controller


class HospitalGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Informacion Hospitalaria")
        self.root.geometry("800x600")
        self.controller = Controller()

        self.crearWidgets()

    def crearWidgets(self):
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)

        tabHospital = ttk.Frame(notebook)
        tabDoctor = ttk.Frame(notebook)
        tabBuscar = ttk.Frame(notebook)

        notebook.add(tabHospital, text="Hospital")
        notebook.add(tabDoctor, text="Agregar Doctor")
        notebook.add(tabBuscar, text="Buscar Doctor")

        self.crearTabHospital(tabHospital)
        self.crearTabDoctor(tabDoctor)
        self.crearTabBuscar(tabBuscar)

    def crearTabHospital(self, tab):
        frame = ttk.LabelFrame(tab, text="Datos del Hospital", padding=20)
        frame.pack(fill='both', expand=True, padx=20, pady=20)

        ttk.Label(frame, text="Nombre Hospital:").grid(row=0, column=0, sticky='w', pady=5)
        self.entryNombreHospital = ttk.Entry(frame, width=40)
        self.entryNombreHospital.grid(row=0, column=1, pady=5, padx=10)

        ttk.Label(frame, text="Direccion:").grid(row=1, column=0, sticky='w', pady=5)
        self.entryDireccionHospital = ttk.Entry(frame, width=40)
        self.entryDireccionHospital.grid(row=1, column=1, pady=5, padx=10)

        ttk.Button(frame, text="Crear Hospital", command=self.crearHospital).grid(row=2, column=0, columnspan=2,
                                                                                  pady=20)

    def crearTabDoctor(self, tab):
        frame = ttk.LabelFrame(tab, text="Datos del Doctor", padding=20)
        frame.pack(fill='both', expand=True, padx=20, pady=20)

        ttk.Label(frame, text="DNI:").grid(row=0, column=0, sticky='w', pady=5)
        self.entryDni = ttk.Entry(frame, width=40)
        self.entryDni.grid(row=0, column=1, pady=5, padx=10)

        ttk.Label(frame, text="Nombre:").grid(row=1, column=0, sticky='w', pady=5)
        self.entryNombreDoctor = ttk.Entry(frame, width=40)
        self.entryNombreDoctor.grid(row=1, column=1, pady=5, padx=10)

        ttk.Label(frame, text="Especialidad:").grid(row=2, column=0, sticky='w', pady=5)
        self.entryEspecialidad = ttk.Entry(frame, width=40)
        self.entryEspecialidad.grid(row=2, column=1, pady=5, padx=10)

        ttk.Label(frame, text="Telefono:").grid(row=3, column=0, sticky='w', pady=5)
        self.entryTelefono = ttk.Entry(frame, width=40)
        self.entryTelefono.grid(row=3, column=1, pady=5, padx=10)

        ttk.Button(frame, text="Agregar Doctor", command=self.agregarDoctor).grid(row=4, column=0, columnspan=2,
                                                                                  pady=20)

    def crearTabBuscar(self, tab):
        frameTop = ttk.Frame(tab)
        frameTop.pack(fill='x', padx=20, pady=20)

        ttk.Label(frameTop, text="DNI a buscar:").pack(side='left', padx=5)
        self.entryBuscarDni = ttk.Entry(frameTop, width=30)
        self.entryBuscarDni.pack(side='left', padx=5)
        ttk.Button(frameTop, text="Buscar", command=self.buscarDoctor).pack(side='left', padx=5)

        frameTable = ttk.Frame(tab)
        frameTable.pack(fill='both', expand=True, padx=20, pady=10)

        scrollbar = ttk.Scrollbar(frameTable)
        scrollbar.pack(side='right', fill='y')

        self.treeResultados = ttk.Treeview(frameTable,
                                           columns=('Campo', 'Valor'),
                                           show='headings',
                                           yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.treeResultados.yview)

        self.treeResultados.heading('Campo', text='Campo')
        self.treeResultados.heading('Valor', text='Valor')
        self.treeResultados.column('Campo', width=200)
        self.treeResultados.column('Valor', width=400)

        self.treeResultados.pack(fill='both', expand=True)

    def crearHospital(self):
        nombre = self.entryNombreHospital.get()
        direccion = self.entryDireccionHospital.get()

        if nombre and direccion:
            self.controller.crearHospital(nombre, direccion)
            messagebox.showinfo("Exito", "Hospital creado correctamente")
            self.entryNombreHospital.delete(0, tk.END)
            self.entryDireccionHospital.delete(0, tk.END)
        else:
            messagebox.showwarning("Advertencia", "Complete todos los campos")

    def agregarDoctor(self):
        dni = self.entryDni.get()
        nombre = self.entryNombreDoctor.get()
        especialidad = self.entryEspecialidad.get()
        telefono = self.entryTelefono.get()

        if dni and nombre and especialidad and telefono:
            if self.controller.agregarDoctor(dni, nombre, especialidad, telefono):
                messagebox.showinfo("Exito", "Doctor agregado correctamente")
                self.entryDni.delete(0, tk.END)
                self.entryNombreDoctor.delete(0, tk.END)
                self.entryEspecialidad.delete(0, tk.END)
                self.entryTelefono.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Debe crear un hospital primero")
        else:
            messagebox.showwarning("Advertencia", "Complete todos los campos")

    def buscarDoctor(self):
        dni = self.entryBuscarDni.get()

        for item in self.treeResultados.get_children():
            self.treeResultados.delete(item)

        if dni:
            resultado = self.controller.searchByDni(dni)

            if resultado:
                self.treeResultados.insert('', 'end', values=('--- DATOS DEL HOSPITAL ---', ''))
                self.treeResultados.insert('', 'end', values=('Nombre Hospital', resultado['hospital']['nombre']))
                self.treeResultados.insert('', 'end', values=('Direccion', resultado['hospital']['direccion']))
                self.treeResultados.insert('', 'end', values=('', ''))
                self.treeResultados.insert('', 'end', values=('--- DATOS DEL DOCTOR ---', ''))
                self.treeResultados.insert('', 'end', values=('DNI', resultado['doctor']['dni']))
                self.treeResultados.insert('', 'end', values=('Nombre', resultado['doctor']['nombre']))
                self.treeResultados.insert('', 'end', values=('Especialidad', resultado['doctor']['especialidad']))
                self.treeResultados.insert('', 'end', values=('Telefono', resultado['doctor']['telefono']))
            else:
                messagebox.showinfo("No encontrado", "No se encontro doctor con ese DNI")
        else:
            messagebox.showwarning("Advertencia", "Ingrese un DNI")


if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalGUI(root)
    root.mainloop()