"""
UI Module
Tkinter GUI for Student Management System
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from .file_ops import FileOperations
from . import utils
import os


class StudentManagementApp:
    """Main application window with menu and interface"""
    
    def __init__(self, root):
        """
        Initialize the application
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.root.title("Sistema de Gerenciamento de Alunos")
        self.root.geometry("800x600")
        
        # Data file path
        self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
        self.data_file = os.path.join(self.data_dir, 'students.json')
        
        # Ensure data directory exists
        os.makedirs(self.data_dir, exist_ok=True)
        
        # Initialize FileOperations instance
        self.file_ops = FileOperations()
        
        # Load students data
        self.students = self.file_ops.read_json_file(self.data_file)
        if not self.students:
            self.students = {}
        
        # Setup UI
        self.create_menu()
        self.create_widgets()
        self.refresh_student_list()
    
    def create_menu(self):
        """Create the application menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Arquivo", menu=file_menu)
        file_menu.add_command(label="Salvar", command=self.save_data)
        file_menu.add_command(label="Exportar TXT", command=self.export_to_txt)
        file_menu.add_separator()
        file_menu.add_command(label="Sair", command=self.root.quit)
        
        # Edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Editar", menu=edit_menu)
        edit_menu.add_command(label="Adicionar Aluno", command=self.show_add_student)
        edit_menu.add_command(label="Remover Aluno", command=self.delete_student)
        edit_menu.add_command(label="Limpar Tudo", command=self.clear_all)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Visualizar", menu=view_menu)
        view_menu.add_command(label="Estatísticas", command=self.show_statistics)
        view_menu.add_command(label="Atualizar", command=self.refresh_student_list)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Ajuda", menu=help_menu)
        help_menu.add_command(label="Sobre", command=self.show_about)
    
    def create_widgets(self):
        """Create the main UI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Sistema de Gerenciamento de Alunos", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=10)
        
        # Search frame
        search_frame = ttk.LabelFrame(main_frame, text="Buscar", padding="5")
        search_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        search_frame.columnconfigure(1, weight=1)
        
        ttk.Label(search_frame, text="Nome ou ID:").grid(row=0, column=0, padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_students())
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var)
        search_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5)
        
        # Student list frame
        list_frame = ttk.LabelFrame(main_frame, text="Lista de Alunos", padding="5")
        list_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)
        
        # Treeview for student list
        columns = ('ID', 'Nome', 'Nota', 'Status')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Define column headings
        self.tree.heading('ID', text='ID')
        self.tree.heading('Nome', text='Nome')
        self.tree.heading('Nota', text='Nota')
        self.tree.heading('Status', text='Status')
        
        # Define column widths
        self.tree.column('ID', width=100)
        self.tree.column('Nome', width=300)
        self.tree.column('Nota', width=100)
        self.tree.column('Status', width=100)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, pady=10)
        
        ttk.Button(button_frame, text="Adicionar Aluno", 
                  command=self.show_add_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Editar Aluno", 
                  command=self.edit_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Remover Aluno", 
                  command=self.delete_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Salvar", 
                  command=self.save_data).pack(side=tk.LEFT, padx=5)
    
    def refresh_student_list(self, filtered_students=None):
        """Refresh the student list display"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Use filtered students if provided, otherwise use all students
        display_students = filtered_students if filtered_students is not None else self.students
        
        # Sort by grade (highest first)
        sorted_students = utils.sort_students_by_grade(display_students)
        
        # Add students to tree
        for student_id, student_data in sorted_students:
            name = student_data.get('name', '')
            grade = student_data.get('grade', 0)
            status = utils.get_status(grade)
            
            self.tree.insert('', tk.END, values=(student_id, name, f"{grade:.2f}", status))
    
    def search_students(self):
        """Search and filter students based on search query"""
        query = self.search_var.get()
        filtered = utils.search_students(self.students, query)
        self.refresh_student_list(filtered)
    
    def show_add_student(self):
        """Show dialog to add a new student"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Adicionar Aluno")
        dialog.geometry("400x200")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Form frame
        form_frame = ttk.Frame(dialog, padding="20")
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # ID field
        ttk.Label(form_frame, text="ID do Aluno:").grid(row=0, column=0, sticky=tk.W, pady=5)
        id_var = tk.StringVar()
        id_entry = ttk.Entry(form_frame, textvariable=id_var, width=30)
        id_entry.grid(row=0, column=1, pady=5, padx=5)
        
        # Name field
        ttk.Label(form_frame, text="Nome:").grid(row=1, column=0, sticky=tk.W, pady=5)
        name_var = tk.StringVar()
        name_entry = ttk.Entry(form_frame, textvariable=name_var, width=30)
        name_entry.grid(row=1, column=1, pady=5, padx=5)
        
        # Grade field
        ttk.Label(form_frame, text="Nota (0-10):").grid(row=2, column=0, sticky=tk.W, pady=5)
        grade_var = tk.StringVar()
        grade_entry = ttk.Entry(form_frame, textvariable=grade_var, width=30)
        grade_entry.grid(row=2, column=1, pady=5, padx=5)
        
        # Buttons
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        def add_student():
            student_id = id_var.get().strip()
            name = name_var.get().strip()
            grade = grade_var.get().strip()
            
            # Validate inputs
            if not student_id:
                messagebox.showerror("Erro", "ID do aluno é obrigatório!")
                return
            
            if student_id in self.students:
                messagebox.showerror("Erro", "ID já existe!")
                return
            
            if not utils.validate_name(name):
                messagebox.showerror("Erro", "Nome inválido!")
                return
            
            if not utils.validate_grade(grade):
                messagebox.showerror("Erro", "Nota deve ser um número entre 0 e 10!")
                return
            
            # Add student
            self.students[student_id] = {
                'name': name,
                'grade': float(grade)
            }
            
            self.refresh_student_list()
            messagebox.showinfo("Sucesso", "Aluno adicionado com sucesso!")
            dialog.destroy()
        
        ttk.Button(button_frame, text="Adicionar", command=add_student).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
        
        id_entry.focus()
    
    def edit_student(self):
        """Edit selected student"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um aluno para editar!")
            return
        
        # Get selected student data
        item = self.tree.item(selection[0])
        student_id = item['values'][0]
        current_data = self.students[student_id]
        
        # Create edit dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Editar Aluno")
        dialog.geometry("400x200")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Form frame
        form_frame = ttk.Frame(dialog, padding="20")
        form_frame.pack(fill=tk.BOTH, expand=True)
        
        # ID (read-only)
        ttk.Label(form_frame, text="ID do Aluno:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Label(form_frame, text=student_id, font=('Arial', 10, 'bold')).grid(row=0, column=1, sticky=tk.W, pady=5)
        
        # Name field
        ttk.Label(form_frame, text="Nome:").grid(row=1, column=0, sticky=tk.W, pady=5)
        name_var = tk.StringVar(value=current_data['name'])
        name_entry = ttk.Entry(form_frame, textvariable=name_var, width=30)
        name_entry.grid(row=1, column=1, pady=5, padx=5)
        
        # Grade field
        ttk.Label(form_frame, text="Nota (0-10):").grid(row=2, column=0, sticky=tk.W, pady=5)
        grade_var = tk.StringVar(value=str(current_data['grade']))
        grade_entry = ttk.Entry(form_frame, textvariable=grade_var, width=30)
        grade_entry.grid(row=2, column=1, pady=5, padx=5)
        
        # Buttons
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        def save_changes():
            name = name_var.get().strip()
            grade = grade_var.get().strip()
            
            if not utils.validate_name(name):
                messagebox.showerror("Erro", "Nome inválido!")
                return
            
            if not utils.validate_grade(grade):
                messagebox.showerror("Erro", "Nota deve ser um número entre 0 e 10!")
                return
            
            # Update student
            self.students[student_id] = {
                'name': name,
                'grade': float(grade)
            }
            
            self.refresh_student_list()
            messagebox.showinfo("Sucesso", "Aluno atualizado com sucesso!")
            dialog.destroy()
        
        ttk.Button(button_frame, text="Salvar", command=save_changes).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancelar", command=dialog.destroy).pack(side=tk.LEFT, padx=5)
    
    def delete_student(self):
        """Delete selected student"""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um aluno para remover!")
            return
        
        # Get selected student
        item = self.tree.item(selection[0])
        student_id = item['values'][0]
        student_name = item['values'][1]
        
        # Confirm deletion
        if messagebox.askyesno("Confirmar", f"Deseja remover o aluno {student_name} (ID: {student_id})?"):
            del self.students[student_id]
            self.refresh_student_list()
            messagebox.showinfo("Sucesso", "Aluno removido com sucesso!")
    
    def clear_all(self):
        """Clear all student data"""
        if messagebox.askyesno("Confirmar", "Deseja remover TODOS os alunos? Esta ação não pode ser desfeita!"):
            self.students = {}
            self.refresh_student_list()
            messagebox.showinfo("Sucesso", "Todos os alunos foram removidos!")
    
    def save_data(self):
        """Save student data to JSON file"""
        try:
            self.file_ops.write_json_file(self.data_file, self.students)
            messagebox.showinfo("Sucesso", "Dados salvos com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar dados: {str(e)}")
    
    def export_to_txt(self):
        """Export student data to text file"""
        if not self.students:
            messagebox.showwarning("Aviso", "Não há dados para exportar!")
            return
        
        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile="alunos_export.txt"
        )
        
        if not filepath:
            return
        
        try:
            # Generate report
            content = "=" * 60 + "\n"
            content += "RELATÓRIO DE ALUNOS\n"
            content += f"Gerado em: {utils.get_current_timestamp()}\n"
            content += "=" * 60 + "\n\n"
            
            sorted_students = utils.sort_students_by_grade(self.students)
            
            for student_id, student_data in sorted_students:
                name = student_data['name']
                grade = student_data['grade']
                status = utils.get_status(grade)
                content += f"ID: {student_id}\n"
                content += f"Nome: {name}\n"
                content += f"Nota: {grade:.2f}\n"
                content += f"Status: {status}\n"
                content += "-" * 60 + "\n"
            
            # Calculate statistics
            grades = [s['grade'] for s in self.students.values()]
            avg = utils.calculate_average(grades)
            passed = sum(1 for g in grades if g >= 6.0)
            failed = len(grades) - passed
            
            content += "\n" + "=" * 60 + "\n"
            content += "ESTATÍSTICAS\n"
            content += "=" * 60 + "\n"
            content += f"Total de alunos: {len(self.students)}\n"
            content += f"Média geral: {avg:.2f}\n"
            content += f"Aprovados: {passed}\n"
            content += f"Reprovados: {failed}\n"
            
            self.file_ops.write_text_file(filepath, content)
            messagebox.showinfo("Sucesso", f"Dados exportados para {filepath}")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao exportar: {str(e)}")
    
    def show_statistics(self):
        """Show statistics dialog"""
        if not self.students:
            messagebox.showinfo("Estatísticas", "Não há alunos cadastrados!")
            return
        
        # Calculate statistics
        grades = [s['grade'] for s in self.students.values()]
        avg = utils.calculate_average(grades)
        passed = sum(1 for g in grades if g >= 6.0)
        failed = len(grades) - passed
        highest = max(grades)
        lowest = min(grades)
        
        stats_msg = f"""
Estatísticas do Sistema:
        
Total de alunos: {len(self.students)}
Média geral: {avg:.2f}
Nota mais alta: {highest:.2f}
Nota mais baixa: {lowest:.2f}
Aprovados (≥ 6.0): {passed}
Reprovados (< 6.0): {failed}
        """
        
        messagebox.showinfo("Estatísticas", stats_msg)
    
    def show_about(self):
        """Show about dialog"""
        about_msg = """
Sistema de Gerenciamento de Alunos
Versão 1.0

Este sistema demonstra:
- Funções modulares
- Leitura e escrita de arquivos (JSON e TXT)
- Interface gráfica com Tkinter
- Operações de entrada/saída

Desenvolvido como projeto educacional.
        """
        messagebox.showinfo("Sobre", about_msg)


def run_app():
    """Run the application"""
    root = tk.Tk()
    app = StudentManagementApp(root)
    root.mainloop()
