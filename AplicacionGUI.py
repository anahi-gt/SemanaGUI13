import tkinter as tk
from tkinter import messagebox, ttk

class RegistroAsistencia:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Registro - Evento 2026")
        self.root.geometry("450x500")
        self.root.config(padx=20, pady=20) # Margen interno para que no esté pegado al borde

        # --- Título de la App ---
        self.titulo = tk.Label(root, text="REGISTRO DE PARTICIPANTES", font=("Helvetica", 14, "bold"))
        self.titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # --- Entrada de Datos (Labels y Entry en Grid) ---
        tk.Label(root, text="Nombre Completo:").grid(row=1, column=0, sticky="w")
        self.input_nombre = tk.Entry(root, width=30)
        self.input_nombre.grid(row=1, column=1, pady=5)

        # --- Botones con Colores ---
        self.btn_add = tk.Button(root, text="Registrar Usuario", command=self.registrar,
                                 bg="#2ecc71", fg="white", width=15)
        self.btn_add.grid(row=2, column=1, pady=10)

        # --- Lista de Datos (Usando Treeview para que parezca Tabla) ---
        # Esto cumple el requisito de "Lista o Tabla" de forma más profesional
        self.tabla = ttk.Treeview(root, columns=("Nombre"), show="headings", height=8)
        self.tabla.heading("Nombre", text="Participantes Confirmados")
        self.tabla.grid(row=3, column=0, columnspan=2, pady=10)

        # --- Botón de Acción Secundaria ---
        self.btn_clear = tk.Button(root, text="Eliminar Selección", command=self.borrar_uno,
                                   bg="#e67e22", fg="white")
        self.btn_clear.grid(row=4, column=0, pady=5)

        self.btn_reset = tk.Button(root, text="Limpiar Todo", command=self.borrar_todo,
                                   bg="#e74c3c", fg="white")
        self.btn_reset.grid(row=4, column=1, pady=5)

    # --- Lógica de la Aplicación ---
    def registrar(self):
        dato = self.input_nombre.get()
        if dato.strip(): # Verifica que no sean solo espacios
            self.tabla.insert("", tk.END, values=(dato,))
            self.input_nombre.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "El campo de nombre no puede estar vacío.")

    def borrar_uno(self):
        try:
            item_seleccionado = self.tabla.selection()[0]
            self.tabla.delete(item_seleccionado)
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona un nombre de la lista para eliminarlo.")

    def borrar_todo(self):
        confirmar = messagebox.askyesno("Confirmar", "¿Deseas vaciar toda la lista?")
        if confirmar:
            for item in self.tabla.get_children():
                self.tabla.delete(item)

if __name__ == "__main__":
    ventana_principal = tk.Tk()
    app = RegistroAsistencia(ventana_principal)
    ventana_principal.mainloop()