"""
Admin GUI Module
Provides admin interface for CRUD operations and fuzzy function configuration
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from database import LaptopDatabase
from fuzzy_functions import FuzzyMembershipFunctions


class AdminGUI:
    """Admin interface for laptop database management and fuzzy configuration"""
    
    def __init__(self, parent, database: LaptopDatabase, fuzzy_functions: FuzzyMembershipFunctions):
        self.parent = parent
        self.database = database
        self.fuzzy_functions = fuzzy_functions
        self.window = None
    
    def show(self):
        """Display the admin interface"""
        self.window = tk.Toplevel(self.parent)
        self.window.title("Admin Panel - Laptop Database Management")
        self.window.geometry("1000x700")
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self.window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_database_tab(notebook)
        self.create_fuzzy_config_tab(notebook)
    
    def create_database_tab(self, notebook):
        """Create database CRUD operations tab"""
        db_frame = ttk.Frame(notebook)
        notebook.add(db_frame, text="Database Management")
        
        # Left side: Laptop list
        left_frame = ttk.Frame(db_frame)
        left_frame.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        
        ttk.Label(left_frame, text="Laptop Database", font=('Arial', 12, 'bold')).pack(pady=5)
        
        # Treeview for laptop list
        columns = ('ID', 'Brand', 'Processor', 'Price', 'RAM', 'Storage')
        self.laptop_tree = ttk.Treeview(left_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.laptop_tree.heading(col, text=col)
            self.laptop_tree.column(col, width=80)
        
        self.laptop_tree.pack(fill='both', expand=True)
        self.laptop_tree.bind('<<TreeviewSelect>>', self.on_laptop_select)
        
        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(left_frame, orient='vertical', command=self.laptop_tree.yview)
        self.laptop_tree.configure(yscrollcommand=scrollbar.set)
        
        # Buttons
        button_frame = ttk.Frame(left_frame)
        button_frame.pack(pady=5)
        
        ttk.Button(button_frame, text="Refresh", command=self.refresh_laptop_list).pack(side='left', padx=2)
        ttk.Button(button_frame, text="Add New", command=self.add_laptop).pack(side='left', padx=2)
        ttk.Button(button_frame, text="Edit", command=self.edit_laptop).pack(side='left', padx=2)
        ttk.Button(button_frame, text="Delete", command=self.delete_laptop).pack(side='left', padx=2)
        
        # Right side: Laptop details
        right_frame = ttk.Frame(db_frame)
        right_frame.pack(side='right', fill='both', expand=True, padx=5, pady=5)
        
        ttk.Label(right_frame, text="Laptop Details", font=('Arial', 12, 'bold')).pack(pady=5)
        
        self.details_text = scrolledtext.ScrolledText(right_frame, width=40, height=25, wrap=tk.WORD)
        self.details_text.pack(fill='both', expand=True)
        
        # Load initial data
        self.refresh_laptop_list()
    
    def create_fuzzy_config_tab(self, notebook):
        """Create fuzzy membership function configuration tab"""
        fuzzy_frame = ttk.Frame(notebook)
        notebook.add(fuzzy_frame, text="Fuzzy Function Configuration")
        
        # Create canvas and scrollbar for scrollable content
        canvas = tk.Canvas(fuzzy_frame)
        scrollbar = ttk.Scrollbar(fuzzy_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Bind mousewheel to scroll
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Top: Attribute and fuzzy set selection
        top_frame = ttk.Frame(scrollable_frame)
        top_frame.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(top_frame, text="Attribute:", font=('Arial', 10, 'bold')).grid(row=0, column=0, padx=5, pady=5, sticky='w')
        
        self.attribute_var = tk.StringVar()
        attributes = ['price', 'ram', 'storage', 'screen_resolution', 'benchmark_score']
        self.attribute_combo = ttk.Combobox(top_frame, textvariable=self.attribute_var, 
                                           values=attributes, state='readonly', width=20)
        self.attribute_combo.grid(row=0, column=1, padx=5, pady=5)
        self.attribute_combo.bind('<<ComboboxSelected>>', self.on_attribute_select)
        
        ttk.Label(top_frame, text="Fuzzy Set:", font=('Arial', 10, 'bold')).grid(row=0, column=2, padx=5, pady=5, sticky='w')
        
        self.fuzzy_set_var = tk.StringVar()
        self.fuzzy_set_combo = ttk.Combobox(top_frame, textvariable=self.fuzzy_set_var, 
                                           state='readonly', width=15)
        self.fuzzy_set_combo.grid(row=0, column=3, padx=5, pady=5)
        self.fuzzy_set_combo.bind('<<ComboboxSelected>>', self.on_fuzzy_set_select)
        
        # Middle: Function type and parameters
        middle_frame = ttk.LabelFrame(scrollable_frame, text="Membership Function Configuration", padding=10)
        middle_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Function type
        ttk.Label(middle_frame, text="Function Type:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        
        self.func_type_var = tk.StringVar()
        func_types = ['triangular', 'trapezoidal', 'gaussian']
        self.func_type_combo = ttk.Combobox(middle_frame, textvariable=self.func_type_var, 
                                           values=func_types, state='readonly', width=15)
        self.func_type_combo.grid(row=0, column=1, padx=5, pady=5, sticky='w')
        self.func_type_combo.bind('<<ComboboxSelected>>', self.on_func_type_change)
        
        # Parameters frame
        self.params_frame = ttk.Frame(middle_frame)
        self.params_frame.grid(row=1, column=0, columnspan=4, pady=10, sticky='ew')
        
        self.param_entries = []
        
        # Buttons
        button_frame = ttk.Frame(middle_frame)
        button_frame.grid(row=2, column=0, columnspan=4, pady=10)
        
        ttk.Button(button_frame, text="Update Function", command=self.update_fuzzy_function).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Reset to Defaults", command=self.reset_fuzzy_defaults).pack(side='left', padx=5)
        
        # Bottom: Current configuration display
        bottom_frame = ttk.LabelFrame(scrollable_frame, text="Current Configuration Summary", padding=10)
        bottom_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.config_text = scrolledtext.ScrolledText(bottom_frame, width=80, height=10, wrap=tk.WORD)
        self.config_text.pack(fill='both', expand=True)
        
        # Load initial configuration
        self.load_fuzzy_config_summary()
    
    def refresh_laptop_list(self):
        """Refresh the laptop list in treeview"""
        # Clear existing items
        for item in self.laptop_tree.get_children():
            self.laptop_tree.delete(item)
        
        # Load laptops
        laptops = self.database.read_all()
        for laptop in laptops:
            self.laptop_tree.insert('', 'end', values=(
                laptop['id'],
                laptop['brand'],
                laptop['processor'],
                f"Rp {laptop['price']:,.0f}",
                f"{laptop['ram']}GB",
                f"{laptop['storage']}GB"
            ))
    
    def on_laptop_select(self, event):
        """Handle laptop selection in treeview"""
        selection = self.laptop_tree.selection()
        if selection:
            item = self.laptop_tree.item(selection[0])
            laptop_id = item['values'][0]
            laptop = self.database.read_by_id(laptop_id)
            
            if laptop:
                details = f"Laptop ID: {laptop['id']}\n\n"
                details += f"Brand: {laptop['brand']}\n"
                details += f"Processor: {laptop['processor']}\n"
                details += f"Price: Rp {laptop['price']:,.0f}\n"
                details += f"RAM: {laptop['ram']} GB\n"
                details += f"Storage: {laptop['storage']} GB\n"
                details += f"Screen Resolution: {laptop['screen_resolution']}\n"
                details += f"Benchmark Score: {laptop['benchmark_score']}\n"
                details += f"Extra RAM Slot: {'Yes' if laptop['ram_slot'] else 'No'}\n"
                details += f"Extra Storage Slot: {'Yes' if laptop['storage_slot'] else 'No'}\n"
                
                self.details_text.delete('1.0', tk.END)
                self.details_text.insert('1.0', details)
    
    def add_laptop(self):
        """Open dialog to add new laptop"""
        self.laptop_form_dialog(mode='add')
    
    def edit_laptop(self):
        """Open dialog to edit selected laptop"""
        selection = self.laptop_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a laptop to edit.")
            return
        
        item = self.laptop_tree.item(selection[0])
        laptop_id = item['values'][0]
        laptop = self.database.read_by_id(laptop_id)
        
        self.laptop_form_dialog(mode='edit', laptop=laptop)
    
    def delete_laptop(self):
        """Delete selected laptop"""
        selection = self.laptop_tree.selection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a laptop to delete.")
            return
        
        item = self.laptop_tree.item(selection[0])
        laptop_id = item['values'][0]
        
        confirm = messagebox.askyesno("Confirm Delete", 
                                      f"Are you sure you want to delete laptop ID {laptop_id}?")
        if confirm:
            if self.database.delete(laptop_id):
                messagebox.showinfo("Success", "Laptop deleted successfully.")
                self.refresh_laptop_list()
                self.details_text.delete('1.0', tk.END)
            else:
                messagebox.showerror("Error", "Failed to delete laptop.")
    
    def laptop_form_dialog(self, mode='add', laptop=None):
        """Create form dialog for adding/editing laptop"""
        dialog = tk.Toplevel(self.window)
        dialog.title(f"{'Add New' if mode == 'add' else 'Edit'} Laptop")
        dialog.geometry("400x500")
        dialog.transient(self.window)
        dialog.grab_set()
        
        # Form fields
        fields = [
            ('Brand', 'brand', 'string'),
            ('Processor', 'processor', 'string'),
            ('Price (Rp)', 'price', 'float'),
            ('RAM (GB)', 'ram', 'int'),
            ('Storage (GB)', 'storage', 'int'),
            ('Screen Resolution', 'screen_resolution', 'int'),
            ('Benchmark Score', 'benchmark_score', 'int'),
        ]
        
        entries = {}
        
        row = 0
        for label, key, dtype in fields:
            ttk.Label(dialog, text=label + ":").grid(row=row, column=0, padx=10, pady=5, sticky='w')
            entry = ttk.Entry(dialog, width=25)
            entry.grid(row=row, column=1, padx=10, pady=5)
            
            if laptop and key in laptop:
                entry.insert(0, str(laptop[key]))
            
            entries[key] = (entry, dtype)
            row += 1
        
        # Boolean fields
        ttk.Label(dialog, text="Extra RAM Slot:").grid(row=row, column=0, padx=10, pady=5, sticky='w')
        ram_slot_var = tk.BooleanVar(value=laptop['ram_slot'] if laptop else False)
        ttk.Checkbutton(dialog, variable=ram_slot_var).grid(row=row, column=1, padx=10, pady=5, sticky='w')
        row += 1
        
        ttk.Label(dialog, text="Extra Storage Slot:").grid(row=row, column=0, padx=10, pady=5, sticky='w')
        storage_slot_var = tk.BooleanVar(value=laptop['storage_slot'] if laptop else False)
        ttk.Checkbutton(dialog, variable=storage_slot_var).grid(row=row, column=1, padx=10, pady=5, sticky='w')
        row += 1
        
        # Buttons
        def save_laptop():
            try:
                laptop_data = {}
                
                for key, (entry, dtype) in entries.items():
                    value = entry.get().strip()
                    if not value:
                        messagebox.showerror("Error", f"Please fill in {key}.")
                        return
                    
                    if dtype == 'int':
                        laptop_data[key] = int(value)
                    elif dtype == 'float':
                        laptop_data[key] = float(value)
                    else:
                        laptop_data[key] = value
                
                laptop_data['ram_slot'] = ram_slot_var.get()
                laptop_data['storage_slot'] = storage_slot_var.get()
                
                if mode == 'add':
                    if self.database.create(laptop_data):
                        messagebox.showinfo("Success", "Laptop added successfully.")
                        dialog.destroy()
                        self.refresh_laptop_list()
                    else:
                        messagebox.showerror("Error", "Failed to add laptop.")
                else:  # edit
                    if self.database.update(laptop['id'], laptop_data):
                        messagebox.showinfo("Success", "Laptop updated successfully.")
                        dialog.destroy()
                        self.refresh_laptop_list()
                    else:
                        messagebox.showerror("Error", "Failed to update laptop.")
            
            except ValueError as e:
                messagebox.showerror("Error", f"Invalid input: {e}")
        
        button_frame = ttk.Frame(dialog)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Save", command=save_laptop).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).pack(side='left', padx=5)
    
    def on_attribute_select(self, event):
        """Handle attribute selection"""
        attribute = self.attribute_var.get()
        if attribute and attribute in self.fuzzy_functions.config:
            fuzzy_sets = list(self.fuzzy_functions.config[attribute].keys())
            self.fuzzy_set_combo['values'] = fuzzy_sets
            if fuzzy_sets:
                self.fuzzy_set_combo.current(0)
                self.on_fuzzy_set_select(None)
    
    def on_fuzzy_set_select(self, event):
        """Handle fuzzy set selection"""
        attribute = self.attribute_var.get()
        fuzzy_set = self.fuzzy_set_var.get()
        
        if attribute and fuzzy_set:
            config = self.fuzzy_functions.get_function_config(attribute, fuzzy_set)
            if config:
                self.func_type_var.set(config['type'])
                self.display_parameters(config['params'])
    
    def on_func_type_change(self, event):
        """Handle function type change"""
        func_type = self.func_type_var.get()
        
        if func_type == 'triangular':
            self.display_parameters([0, 0, 0], labels=['a (left)', 'b (peak)', 'c (right)'])
        elif func_type == 'trapezoidal':
            self.display_parameters([0, 0, 0, 0], labels=['a (left)', 'b (left shoulder)', 'c (right shoulder)', 'd (right)'])
        elif func_type == 'gaussian':
            self.display_parameters([0, 1], labels=['mean', 'std_dev'])
    
    def display_parameters(self, params, labels=None):
        """Display parameter entry fields"""
        # Clear existing entries
        for widget in self.params_frame.winfo_children():
            widget.destroy()
        
        self.param_entries = []
        
        if not labels:
            labels = [f'Param {i+1}' for i in range(len(params))]
        
        for i, (param, label) in enumerate(zip(params, labels)):
            ttk.Label(self.params_frame, text=f"{label}:").grid(row=i, column=0, padx=5, pady=5, sticky='w')
            entry = ttk.Entry(self.params_frame, width=15)
            entry.insert(0, str(param))
            entry.grid(row=i, column=1, padx=5, pady=5)
            self.param_entries.append(entry)
    
    def update_fuzzy_function(self):
        """Update fuzzy membership function configuration"""
        attribute = self.attribute_var.get()
        fuzzy_set = self.fuzzy_set_var.get()
        func_type = self.func_type_var.get()
        
        if not all([attribute, fuzzy_set, func_type]):
            messagebox.showwarning("Incomplete", "Please select attribute, fuzzy set, and function type.")
            return
        
        try:
            params = [float(entry.get()) for entry in self.param_entries]
            
            if self.fuzzy_functions.update_membership_function(attribute, fuzzy_set, func_type, params):
                messagebox.showinfo("Success", "Fuzzy function updated successfully.")
                self.load_fuzzy_config_summary()
            else:
                messagebox.showerror("Error", "Failed to update fuzzy function.")
        
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numeric parameters.")
    
    def reset_fuzzy_defaults(self):
        """Reset fuzzy functions to default configuration"""
        confirm = messagebox.askyesno("Confirm Reset", 
                                      "Are you sure you want to reset all fuzzy functions to defaults?")
        if confirm:
            self.fuzzy_functions.initialize_default_config()
            messagebox.showinfo("Success", "Fuzzy functions reset to defaults.")
            self.load_fuzzy_config_summary()
            
            # Refresh current selection
            if self.attribute_var.get() and self.fuzzy_set_var.get():
                self.on_fuzzy_set_select(None)
    
    def load_fuzzy_config_summary(self):
        """Load and display fuzzy configuration summary"""
        summary = "=== Fuzzy Membership Function Configuration ===\n\n"
        
        for attribute, fuzzy_sets in self.fuzzy_functions.config.items():
            summary += f"{attribute.upper().replace('_', ' ')}:\n"
            for fuzzy_set, config in fuzzy_sets.items():
                summary += f"  {fuzzy_set}: {config['type']} {config['params']}\n"
            summary += "\n"
        
        self.config_text.delete('1.0', tk.END)
        self.config_text.insert('1.0', summary)
        
        # Set initial selection
        if not self.attribute_var.get():
            self.attribute_combo.current(0)
            self.on_attribute_select(None)
