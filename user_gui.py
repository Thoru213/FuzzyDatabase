"""
User GUI Module
Provides user interface for laptop recommendations using fuzzy queries
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from database import LaptopDatabase
from fuzzy_functions import FuzzyMembershipFunctions
from tahani_query import TahaniFuzzyQuery


class UserGUI:
    """User interface for laptop recommendations"""
    
    def __init__(self, parent, database: LaptopDatabase, fuzzy_functions: FuzzyMembershipFunctions):
        self.parent = parent
        self.database = database
        self.fuzzy_functions = fuzzy_functions
        self.query_engine = TahaniFuzzyQuery(database, fuzzy_functions)
        self.window = None
        
        # Selection variables
        self.selected_criteria = {}
        self.operator_var = None
        self.extra_filters = {}
    
    def show(self):
        """Display the user interface"""
        self.window = tk.Toplevel(self.parent)
        self.window.title("Laptop Recommendation System - Find Your Perfect Laptop")
        self.window.geometry("900x750")
        
        # Create canvas and scrollbar for scrollable content
        canvas = tk.Canvas(self.window)
        scrollbar = ttk.Scrollbar(self.window, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side="right", fill="y", padx=(0, 10), pady=10)
        
        # Bind mousewheel to scroll
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Main container (now inside scrollable frame)
        main_frame = ttk.Frame(scrollable_frame)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Title
        title_label = ttk.Label(main_frame, text="🔍 Laptop Recommendation System", 
                               font=('Arial', 16, 'bold'))
        title_label.pack(pady=10)
        
        # Instructions
        instructions = ttk.Label(main_frame, 
                                text="Select your preferences below to find laptops that match your needs.",
                                font=('Arial', 10))
        instructions.pack(pady=5)
        
        # Criteria selection frame
        criteria_frame = ttk.LabelFrame(main_frame, text="Select Your Preferences", padding=15)
        criteria_frame.pack(fill='both', expand=True, pady=10)
        
        self.create_criteria_widgets(criteria_frame)
        
        # Additional filters frame
        filters_frame = ttk.LabelFrame(main_frame, text="Additional Requirements (Optional)", padding=15)
        filters_frame.pack(fill='x', pady=10)
        
        self.create_filter_widgets(filters_frame)
        
        # Operator selection frame
        operator_frame = ttk.LabelFrame(main_frame, text="Matching Logic", padding=15)
        operator_frame.pack(fill='x', pady=10)
        
        self.create_operator_widgets(operator_frame)
        
        # Search button
        search_button = ttk.Button(main_frame, text="🔍 Find Recommendations", 
                                   command=self.search_laptops, style='Accent.TButton')
        search_button.pack(pady=10)
        
        # Results frame
        results_frame = ttk.LabelFrame(main_frame, text="Recommended Laptops", padding=10)
        results_frame.pack(fill='both', expand=True, pady=10)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, width=80, height=15, 
                                                      wrap=tk.WORD, font=('Courier', 9))
        self.results_text.pack(fill='both', expand=True)
    
    def create_criteria_widgets(self, parent):
        """Create fuzzy criteria selection widgets"""
        fuzzy_sets = self.fuzzy_functions.get_all_fuzzy_sets()
        
        self.criteria_vars = {}
        
        row = 0
        
        # Price
        if 'price' in fuzzy_sets:
            ttk.Label(parent, text="Price Range:", font=('Arial', 10, 'bold')).grid(
                row=row, column=0, padx=10, pady=5, sticky='w')
            
            price_var = tk.StringVar(value="")
            self.criteria_vars['price'] = price_var
            
            for i, option in enumerate(fuzzy_sets['price']):
                ttk.Radiobutton(parent, text=option.title(), variable=price_var, 
                              value=option).grid(row=row, column=i+1, padx=5, pady=5)
            
            ttk.Radiobutton(parent, text="Any", variable=price_var, 
                          value="").grid(row=row, column=len(fuzzy_sets['price'])+1, padx=5, pady=5)
            row += 1
        
        # RAM
        if 'ram' in fuzzy_sets:
            ttk.Label(parent, text="RAM Size:", font=('Arial', 10, 'bold')).grid(
                row=row, column=0, padx=10, pady=5, sticky='w')
            
            ram_var = tk.StringVar(value="")
            self.criteria_vars['ram'] = ram_var
            
            for i, option in enumerate(fuzzy_sets['ram']):
                ttk.Radiobutton(parent, text=option.title(), variable=ram_var, 
                              value=option).grid(row=row, column=i+1, padx=5, pady=5)
            
            ttk.Radiobutton(parent, text="Any", variable=ram_var, 
                          value="").grid(row=row, column=len(fuzzy_sets['ram'])+1, padx=5, pady=5)
            row += 1
        
        # Storage
        if 'storage' in fuzzy_sets:
            ttk.Label(parent, text="Storage Size:", font=('Arial', 10, 'bold')).grid(
                row=row, column=0, padx=10, pady=5, sticky='w')
            
            storage_var = tk.StringVar(value="")
            self.criteria_vars['storage'] = storage_var
            
            for i, option in enumerate(fuzzy_sets['storage']):
                ttk.Radiobutton(parent, text=option.title(), variable=storage_var, 
                              value=option).grid(row=row, column=i+1, padx=5, pady=5)
            
            ttk.Radiobutton(parent, text="Any", variable=storage_var, 
                          value="").grid(row=row, column=len(fuzzy_sets['storage'])+1, padx=5, pady=5)
            row += 1
        
        # Screen Resolution
        if 'screen_resolution' in fuzzy_sets:
            ttk.Label(parent, text="Screen Resolution:", font=('Arial', 10, 'bold')).grid(
                row=row, column=0, padx=10, pady=5, sticky='w')
            
            resolution_var = tk.StringVar(value="")
            self.criteria_vars['screen_resolution'] = resolution_var
            
            for i, option in enumerate(fuzzy_sets['screen_resolution']):
                ttk.Radiobutton(parent, text=option.title(), variable=resolution_var, 
                              value=option).grid(row=row, column=i+1, padx=5, pady=5)
            
            ttk.Radiobutton(parent, text="Any", variable=resolution_var, 
                          value="").grid(row=row, column=len(fuzzy_sets['screen_resolution'])+1, padx=5, pady=5)
            row += 1
        
        # Benchmark Score
        if 'benchmark_score' in fuzzy_sets:
            ttk.Label(parent, text="Performance:", font=('Arial', 10, 'bold')).grid(
                row=row, column=0, padx=10, pady=5, sticky='w')
            
            benchmark_var = tk.StringVar(value="")
            self.criteria_vars['benchmark_score'] = benchmark_var
            
            for i, option in enumerate(fuzzy_sets['benchmark_score']):
                ttk.Radiobutton(parent, text=option.title(), variable=benchmark_var, 
                              value=option).grid(row=row, column=i+1, padx=5, pady=5)
            
            ttk.Radiobutton(parent, text="Any", variable=benchmark_var, 
                          value="").grid(row=row, column=len(fuzzy_sets['benchmark_score'])+1, padx=5, pady=5)
            row += 1
    
    def create_filter_widgets(self, parent):
        """Create additional filter widgets"""
        # RAM Slot
        self.ram_slot_var = tk.StringVar(value="any")
        ttk.Label(parent, text="Extra RAM Slot Required?").grid(row=0, column=0, padx=10, pady=5, sticky='w')
        ttk.Radiobutton(parent, text="Yes", variable=self.ram_slot_var, value="yes").grid(row=0, column=1, padx=5)
        ttk.Radiobutton(parent, text="No", variable=self.ram_slot_var, value="no").grid(row=0, column=2, padx=5)
        ttk.Radiobutton(parent, text="Any", variable=self.ram_slot_var, value="any").grid(row=0, column=3, padx=5)
        
        # Storage Slot
        self.storage_slot_var = tk.StringVar(value="any")
        ttk.Label(parent, text="Extra Storage Slot Required?").grid(row=1, column=0, padx=10, pady=5, sticky='w')
        ttk.Radiobutton(parent, text="Yes", variable=self.storage_slot_var, value="yes").grid(row=1, column=1, padx=5)
        ttk.Radiobutton(parent, text="No", variable=self.storage_slot_var, value="no").grid(row=1, column=2, padx=5)
        ttk.Radiobutton(parent, text="Any", variable=self.storage_slot_var, value="any").grid(row=1, column=3, padx=5)
        
        # Processor Type
        self.processor_type_var = tk.StringVar(value="any")
        ttk.Label(parent, text="Processor Preference?").grid(row=2, column=0, padx=10, pady=5, sticky='w')
        ttk.Radiobutton(parent, text="Intel", variable=self.processor_type_var, value="intel").grid(row=2, column=1, padx=5)
        ttk.Radiobutton(parent, text="AMD", variable=self.processor_type_var, value="amd").grid(row=2, column=2, padx=5)
        ttk.Radiobutton(parent, text="Any", variable=self.processor_type_var, value="any").grid(row=2, column=3, padx=5)
    
    def create_operator_widgets(self, parent):
        """Create logical operator selection widgets"""
        ttk.Label(parent, text="How should the criteria be matched?", 
                 font=('Arial', 10, 'bold')).pack(anchor='w', pady=5)
        
        self.operator_var = tk.StringVar(value="AND")
        
        and_frame = ttk.Frame(parent)
        and_frame.pack(fill='x', pady=5)
        ttk.Radiobutton(and_frame, text="AND (Must satisfy ALL selected criteria)", 
                       variable=self.operator_var, value="AND").pack(anchor='w')
        ttk.Label(and_frame, text="   → Stricter matching, fewer but more relevant results", 
                 font=('Arial', 9), foreground='gray').pack(anchor='w')
        
        or_frame = ttk.Frame(parent)
        or_frame.pack(fill='x', pady=5)
        ttk.Radiobutton(or_frame, text="OR (Can satisfy ANY selected criteria)", 
                       variable=self.operator_var, value="OR").pack(anchor='w')
        ttk.Label(or_frame, text="   → Flexible matching, more results with varied relevance", 
                 font=('Arial', 9), foreground='gray').pack(anchor='w')
    
    def search_laptops(self):
        """Execute fuzzy query and display recommendations"""
        # Collect selected criteria
        criteria = {}
        for attribute, var in self.criteria_vars.items():
            value = var.get()
            if value:  # Only include non-empty selections
                criteria[attribute] = value
        
        if not criteria:
            messagebox.showwarning("No Criteria", 
                                 "Please select at least one preference criterion.")
            return
        
        # Collect extra filters
        extra_filters = {}
        
        if self.ram_slot_var.get() == "yes":
            extra_filters['ram_slot'] = True
        elif self.ram_slot_var.get() == "no":
            extra_filters['ram_slot'] = False
        
        if self.storage_slot_var.get() == "yes":
            extra_filters['storage_slot'] = True
        elif self.storage_slot_var.get() == "no":
            extra_filters['storage_slot'] = False
        
        if self.processor_type_var.get() in ["intel", "amd"]:
            extra_filters['processor_type'] = self.processor_type_var.get()
        
        # Get operator
        operator = self.operator_var.get()
        
        # Execute query
        results = self.query_engine.get_recommendations(
            criteria=criteria,
            operator=operator,
            extra_filters=extra_filters if extra_filters else None,
            top_n=10
        )
        
        # Display results
        self.display_results(results, criteria, operator)
    
    def display_results(self, results, criteria, operator):
        """Display search results"""
        self.results_text.delete('1.0', tk.END)
        
        # Header
        header = "="*80 + "\n"
        header += "LAPTOP RECOMMENDATIONS\n"
        header += "="*80 + "\n\n"
        
        # Query explanation
        header += self.query_engine.explain_query(criteria, operator)
        header += "\n\n"
        
        if results:
            header += f"Found {len(results)} matching laptop(s):\n"
            header += "="*80 + "\n"
        else:
            header += "No laptops found matching your criteria.\n"
            header += "Try adjusting your preferences or using OR logic for more results.\n"
        
        self.results_text.insert('1.0', header)
        
        # Display each result
        for i, result in enumerate(results, 1):
            laptop = result['laptop']
            membership = result['membership_degree']
            individual = result['individual_memberships']
            
            output = f"\n{i}. {laptop['brand']} - {laptop['processor']}\n"
            output += f"   Price: ${laptop['price']:.2f}\n"
            output += f"   RAM: {laptop['ram']}GB | Storage: {laptop['storage']}GB\n"
            output += f"   Screen: {laptop['screen_resolution']}p | Benchmark: {laptop['benchmark_score']}\n"
            output += f"   Extra Slots: RAM={'✓' if laptop.get('ram_slot') else '✗'}, "
            output += f"Storage={'✓' if laptop.get('storage_slot') else '✗'}\n"
            output += f"\n   ⭐ Overall Match Score: {membership:.3f} ({membership*100:.1f}%)\n"
            output += f"   Individual Scores: "
            output += ", ".join([f"{k.replace('_', ' ').title()}: {v:.3f}" for k, v in individual.items()])
            output += "\n" + "-"*80 + "\n"
            
            self.results_text.insert(tk.END, output)
        
        # Scroll to top
        self.results_text.see('1.0')
