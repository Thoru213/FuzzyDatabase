"""
User GUI Module
Provides user interface for laptop recommendations using fuzzy queries
Enhanced with colorful and interactive design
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
        self.window.title("Laptop Recommendation System")
        self.window.geometry("1400x800")
        self.window.configure(bg="#f5f5f5")
        
        # Main container
        main_container = tk.Frame(self.window, bg="#f5f5f5")
        main_container.pack(fill='both', expand=True)
        
        # LEFT SIDE: Blue search panel
        left_container = tk.Frame(main_container, bg="#1976D2", width=420)
        left_container.pack(side='left', fill='both', padx=0, pady=0)
        left_container.pack_propagate(False)
        
        # Create canvas and scrollbar for scrollable content
        canvas = tk.Canvas(left_container, bg="#1976D2", highlightthickness=0)
        scrollbar = ttk.Scrollbar(left_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#1976D2")
        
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
        
        # Main container (now inside scrollable frame)
        main_frame = tk.Frame(scrollable_frame, bg="#1976D2")
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Header title
        header_label = tk.Label(main_frame, text="Search for your laptop", 
                               bg="#1976D2", fg="white", 
                               font=('Arial', 20, 'bold'), anchor='w')
        header_label.pack(fill='x', pady=(0, 25))
        
        # Create all input sections
        self.create_criteria_widgets(main_frame)
        self.create_filter_widgets(main_frame)
        self.create_operator_widgets(main_frame)
        
        # Search button at bottom
        button_container = tk.Frame(main_frame, bg="#1976D2")
        button_container.pack(fill='x', pady=(20, 10))
        
        self.search_button = tk.Button(button_container, text="Search", 
                                      command=self.search_laptops,
                                      bg="#FFC107", fg="#000000", 
                                      font=('Arial', 14, 'bold'),
                                      relief="flat", bd=0, cursor="hand2",
                                      padx=40, pady=12, 
                                      activebackground="#FFB300",
                                      activeforeground="#000000")
        self.search_button.pack(fill='x')
        
        # Hover effects for search button
        def on_enter(e):
            self.search_button['bg'] = '#FFB300'
        
        def on_leave(e):
            self.search_button['bg'] = '#FFC107'
        
        self.search_button.bind("<Enter>", on_enter)
        self.search_button.bind("<Leave>", on_leave)
        
        # RIGHT SIDE: Results with laptop image and info
        right_container = tk.Frame(main_container, bg="#f5f5f5")
        right_container.pack(side='right', fill='both', expand=True, padx=20, pady=20)
        
        # Top section with call to action
        top_section = tk.Frame(right_container, bg="#f5f5f5")
        top_section.pack(fill='x', pady=(0, 20))
        
        # Call to action text
        cta_label1 = tk.Label(top_section, text="Find your laptop", 
                             bg="#f5f5f5", fg="#1976D2",
                             font=('Arial', 18, 'normal'))
        cta_label1.pack(anchor='e', pady=(0, 0))
        
        cta_label2 = tk.Label(top_section, text="in 6 easy steps!", 
                             bg="#f5f5f5", fg="#1976D2",
                             font=('Arial', 18, 'bold'))
        cta_label2.pack(anchor='e', pady=(0, 10))
        
        start_button = tk.Button(top_section, text="Start Here!", 
                                command=lambda: messagebox.showinfo("Info", "Select your preferences on the left panel and click Search!"),
                                bg="#1976D2", fg="white", 
                                font=('Arial', 12, 'bold'),
                                relief="flat", cursor="hand2",
                                padx=30, pady=10,
                                activebackground="#1565C0",
                                activeforeground="white")
        start_button.pack(anchor='e')
        
        # Results section
        results_frame = tk.Frame(right_container, bg="white", relief="solid", bd=1)
        results_frame.pack(fill='both', expand=True)
        
        # Results text with custom styling
        self.results_text = scrolledtext.ScrolledText(results_frame, width=60, height=35, 
                                                      wrap=tk.WORD, font=('Arial', 10),
                                                      bg="white", fg="#333333",
                                                      relief="flat", bd=0, padx=20, pady=20)
        self.results_text.pack(fill='both', expand=True)
        
        # Configure text tags for colorful results
        self.results_text.tag_config("header", foreground="#1976D2", font=('Arial', 12, 'bold'))
        self.results_text.tag_config("laptop_name", foreground="#1976D2", font=('Arial', 11, 'bold'))
        self.results_text.tag_config("price", foreground="#4CAF50", font=('Arial', 10, 'bold'))
        self.results_text.tag_config("specs", foreground="#666666", font=('Arial', 9))
        self.results_text.tag_config("score", foreground="#FF5722", font=('Arial', 9, 'bold'))
        self.results_text.tag_config("separator", foreground="#E0E0E0")
        
        # Initial message
        initial_msg = "Welcome! \n\nSelect your laptop preferences from the left panel:\n\n"
        initial_msg += "1. Choose your preferred Price Range\n"
        initial_msg += "2. Select RAM Size\n"
        initial_msg += "3. Pick Storage Capacity\n"
        initial_msg += "4. Choose Screen Resolution\n"
        initial_msg += "5. Select Performance Level\n"
        initial_msg += "6. Set additional filters (optional)\n\n"
        initial_msg += "Then click the 'Search' button to find your perfect laptop!"
        
        self.results_text.insert('1.0', initial_msg)
        self.results_text.tag_add("header", "1.0", "1.end")
    
    def create_criteria_widgets(self, parent):
        """Create fuzzy criteria selection widgets matching the reference design"""
        parent.configure(bg="#1976D2")
        fuzzy_sets = self.fuzzy_functions.get_all_fuzzy_sets()
        
        self.criteria_vars = {}
        
        # Price Range (Dropdown style)
        if 'price' in fuzzy_sets:
            label = tk.Label(parent, text="Price Range", 
                           bg="#1976D2", fg="white",
                           font=('Arial', 11, 'normal'), anchor='w')
            label.pack(fill='x', pady=(0, 5))
            
            price_var = tk.StringVar(value="")
            self.criteria_vars['price'] = price_var
            
            # Dropdown-style button
            price_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
            price_frame.pack(fill='x', pady=(0, 15))
            
            options_list = ["Any"] + [opt.title() for opt in fuzzy_sets['price']]
            price_combo = ttk.Combobox(price_frame, textvariable=price_var, 
                                      values=options_list, state='readonly',
                                      font=('Arial', 11), width=35)
            price_combo.set("Select Price Range ▼")
            price_combo.pack(fill='x', padx=2, pady=2)
            price_combo.bind('<<ComboboxSelected>>', lambda e: price_var.set(price_combo.get() if price_combo.get() != "Any" else ""))
        
        # RAM (Dropdown style)
        if 'ram' in fuzzy_sets:
            label = tk.Label(parent, text="RAM Size", 
                           bg="#1976D2", fg="white",
                           font=('Arial', 11, 'normal'), anchor='w')
            label.pack(fill='x', pady=(0, 5))
            
            ram_var = tk.StringVar(value="")
            self.criteria_vars['ram'] = ram_var
            
            ram_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
            ram_frame.pack(fill='x', pady=(0, 15))
            
            options_list = ["Any"] + [opt.title() for opt in fuzzy_sets['ram']]
            ram_combo = ttk.Combobox(ram_frame, textvariable=ram_var, 
                                    values=options_list, state='readonly',
                                    font=('Arial', 11), width=35)
            ram_combo.set("Select RAM Size ▼")
            ram_combo.pack(fill='x', padx=2, pady=2)
            ram_combo.bind('<<ComboboxSelected>>', lambda e: ram_var.set(ram_combo.get() if ram_combo.get() != "Any" else ""))
        
        # Storage (Slider style)
        if 'storage' in fuzzy_sets:
            label = tk.Label(parent, text="Storage Capacity", 
                           bg="#1976D2", fg="white",
                           font=('Arial', 11, 'normal'), anchor='w')
            label.pack(fill='x', pady=(0, 5))
            
            storage_var = tk.StringVar(value="")
            self.criteria_vars['storage'] = storage_var
            
            storage_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
            storage_frame.pack(fill='x', pady=(0, 15))
            
            options_list = ["Any"] + [opt.title() for opt in fuzzy_sets['storage']]
            storage_combo = ttk.Combobox(storage_frame, textvariable=storage_var, 
                                        values=options_list, state='readonly',
                                        font=('Arial', 11), width=35)
            storage_combo.set("Select Storage ▼")
            storage_combo.pack(fill='x', padx=2, pady=2)
            storage_combo.bind('<<ComboboxSelected>>', lambda e: storage_var.set(storage_combo.get() if storage_combo.get() != "Any" else ""))
        
        # Screen Resolution (Dropdown style)
        if 'screen_resolution' in fuzzy_sets:
            label = tk.Label(parent, text="Display Quality", 
                           bg="#1976D2", fg="white",
                           font=('Arial', 11, 'normal'), anchor='w')
            label.pack(fill='x', pady=(0, 5))
            
            resolution_var = tk.StringVar(value="")
            self.criteria_vars['screen_resolution'] = resolution_var
            
            resolution_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
            resolution_frame.pack(fill='x', pady=(0, 15))
            
            options_list = ["Any"] + [opt.title() for opt in fuzzy_sets['screen_resolution']]
            resolution_combo = ttk.Combobox(resolution_frame, textvariable=resolution_var, 
                                          values=options_list, state='readonly',
                                          font=('Arial', 11), width=35)
            resolution_combo.set("Select Display Quality ▼")
            resolution_combo.pack(fill='x', padx=2, pady=2)
            resolution_combo.bind('<<ComboboxSelected>>', lambda e: resolution_var.set(resolution_combo.get() if resolution_combo.get() != "Any" else ""))
        
        # Performance (Dropdown style)
        if 'benchmark_score' in fuzzy_sets:
            label = tk.Label(parent, text="Performance Level", 
                           bg="#1976D2", fg="white",
                           font=('Arial', 11, 'normal'), anchor='w')
            label.pack(fill='x', pady=(0, 5))
            
            benchmark_var = tk.StringVar(value="")
            self.criteria_vars['benchmark_score'] = benchmark_var
            
            benchmark_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
            benchmark_frame.pack(fill='x', pady=(0, 15))
            
            options_list = ["Any"] + [opt.title() for opt in fuzzy_sets['benchmark_score']]
            benchmark_combo = ttk.Combobox(benchmark_frame, textvariable=benchmark_var, 
                                          values=options_list, state='readonly',
                                          font=('Arial', 11), width=35)
            benchmark_combo.set("Select Performance ▼")
            benchmark_combo.pack(fill='x', padx=2, pady=2)
            benchmark_combo.bind('<<ComboboxSelected>>', lambda e: benchmark_var.set(benchmark_combo.get() if benchmark_combo.get() != "Any" else ""))
    
    def create_filter_widgets(self, parent):
        """Create additional filter widgets matching the reference design"""
        parent.configure(bg="#1976D2")
        
        # RAM Slot
        ram_label = tk.Label(parent, text="Extra RAM Slot (Optional)", 
                            bg="#1976D2", fg="white",
                            font=('Arial', 11, 'normal'), anchor='w')
        ram_label.pack(fill='x', pady=(0, 5))
        
        self.ram_slot_var = tk.StringVar(value="any")
        
        ram_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
        ram_frame.pack(fill='x', pady=(0, 15))
        
        ram_combo = ttk.Combobox(ram_frame, textvariable=self.ram_slot_var, 
                                values=["Any", "Yes", "No"], state='readonly',
                                font=('Arial', 11), width=35)
        ram_combo.set("Select RAM Slot ▼")
        ram_combo.pack(fill='x', padx=2, pady=2)
        ram_combo.bind('<<ComboboxSelected>>', lambda e: self.ram_slot_var.set(ram_combo.get().lower() if ram_combo.get() != "Any" else "any"))
        
        # Storage Slot
        storage_label = tk.Label(parent, text="Extra Storage Slot (Optional)", 
                                bg="#1976D2", fg="white",
                                font=('Arial', 11, 'normal'), anchor='w')
        storage_label.pack(fill='x', pady=(0, 5))
        
        self.storage_slot_var = tk.StringVar(value="any")
        
        storage_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
        storage_frame.pack(fill='x', pady=(0, 15))
        
        storage_combo = ttk.Combobox(storage_frame, textvariable=self.storage_slot_var, 
                                    values=["Any", "Yes", "No"], state='readonly',
                                    font=('Arial', 11), width=35)
        storage_combo.set("Select Storage Slot ▼")
        storage_combo.pack(fill='x', padx=2, pady=2)
        storage_combo.bind('<<ComboboxSelected>>', lambda e: self.storage_slot_var.set(storage_combo.get().lower() if storage_combo.get() != "Any" else "any"))
        
        # Processor Type
        proc_label = tk.Label(parent, text="Processor Brand (Optional)", 
                             bg="#1976D2", fg="white",
                             font=('Arial', 11, 'normal'), anchor='w')
        proc_label.pack(fill='x', pady=(0, 5))
        
        self.processor_type_var = tk.StringVar(value="any")
        
        proc_frame = tk.Frame(parent, bg="#FFC107", relief="flat")
        proc_frame.pack(fill='x', pady=(0, 15))
        
        proc_combo = ttk.Combobox(proc_frame, textvariable=self.processor_type_var, 
                                 values=["Any", "Intel", "AMD"], state='readonly',
                                 font=('Arial', 11), width=35)
        proc_combo.set("Select Processor Brand ▼")
        proc_combo.pack(fill='x', padx=2, pady=2)
        proc_combo.bind('<<ComboboxSelected>>', lambda e: self.processor_type_var.set(proc_combo.get().lower() if proc_combo.get() != "Any" else "any"))
    
    def create_operator_widgets(self, parent):
        """Create logical operator selection widgets matching the reference design"""
        parent.configure(bg="#1976D2")
        
        info_label = tk.Label(parent, 
                             text="Combine Criteria With:",
                             bg="#1976D2", fg="white", font=('Arial', 11, 'normal'),
                             anchor='w')
        info_label.pack(fill='x', pady=(0, 10))
        
        self.operator_var = tk.StringVar(value="AND")
        
        # AND option
        and_frame = tk.Frame(parent, bg="white", relief="flat", pady=8, padx=12)
        and_frame.pack(fill='x', pady=5)
        
        and_radio = tk.Radiobutton(and_frame, text="AND - Match All Criteria", 
                                   variable=self.operator_var, value="AND",
                                   bg="white", fg="#2c3e50", font=('Arial', 10, 'bold'),
                                   activebackground="#f5f5f5", selectcolor="#FFC107",
                                   cursor="hand2")
        and_radio.pack(anchor='w')
        
        and_desc = tk.Label(and_frame, 
                           text="   → Must satisfy ALL selected criteria\n   → Fewer results but higher relevance",
                           bg="white", fg="#7f8c8d", font=('Arial', 8), justify='left')
        and_desc.pack(anchor='w', padx=20)
        
        # OR option
        or_frame = tk.Frame(parent, bg="white", relief="flat", pady=8, padx=12)
        or_frame.pack(fill='x', pady=5)
        
        or_radio = tk.Radiobutton(or_frame, text="OR - Match Any Criteria", 
                                  variable=self.operator_var, value="OR",
                                  bg="white", fg="#2c3e50", font=('Arial', 10, 'bold'),
                                  activebackground="#f5f5f5", selectcolor="#FFC107",
                                  cursor="hand2")
        or_radio.pack(anchor='w')
        
        or_desc = tk.Label(or_frame,
                          text="   → Can satisfy ANY selected criteria\n   → More results with varied relevance",
                          bg="white", fg="#7f8c8d", font=('Arial', 8), justify='left')
        or_desc.pack(anchor='w', padx=20)
    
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
        """Display search results with colorful formatting"""
        self.results_text.delete('1.0', tk.END)
        
        # Header with styling
        header = "="*70 + "\n"
        header += "🎉 YOUR PERSONALIZED LAPTOP RECOMMENDATIONS\n"
        header += "="*70 + "\n\n"
        
        self.results_text.insert('1.0', header)
        self.results_text.tag_add("header", "1.0", "3.end")
        
        # Query explanation
        explanation = "🔍 Search Criteria:\n"
        for attribute, fuzzy_set in criteria.items():
            explanation += f"   • {attribute.replace('_', ' ').title()}: {fuzzy_set.title()}\n"
        
        explanation += f"\n🎲 Matching Logic: {operator}\n"
        if operator.upper() == "AND":
            explanation += "   → All criteria must be reasonably satisfied\n"
        else:
            explanation += "   → At least one criterion must be well satisfied\n"
        
        explanation += "\n" + "-"*70 + "\n\n"
        
        current_pos = self.results_text.index(tk.END)
        self.results_text.insert(tk.END, explanation)
        self.results_text.tag_add("specs", current_pos, self.results_text.index(tk.END))
        
        if results:
            summary = f"✨ Found {len(results)} matching laptop(s) ✨\n"
            summary += "="*70 + "\n\n"
            
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, summary)
            self.results_text.tag_add("score", current_pos, self.results_text.index(tk.END))
        else:
            no_results = "😕 No laptops found matching your criteria.\n\n"
            no_results += "💡 Suggestions:\n"
            no_results += "   • Try using OR logic for more flexible matching\n"
            no_results += "   • Adjust your criteria to be less restrictive\n"
            no_results += "   • Select 'Any' for some preferences\n"
            
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, no_results)
            self.results_text.tag_add("specs", current_pos, self.results_text.index(tk.END))
            return
        
        # Display each result with colors
        for i, result in enumerate(results, 1):
            laptop = result['laptop']
            membership = result['membership_degree']
            individual = result['individual_memberships']
            
            # Laptop name with ranking
            rank_medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            name_line = f"{rank_medal} {laptop['brand']} - {laptop['processor']}\n"
            
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, name_line)
            self.results_text.tag_add("laptop_name", current_pos, self.results_text.index(tk.END))
            
            # Price in green
            price_line = f"   💰 Price: Rp {laptop['price']:,.0f}\n"
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, price_line)
            self.results_text.tag_add("price", current_pos, self.results_text.index(tk.END))
            
            # Specs
            specs_line = f"   🧠 RAM: {laptop['ram']}GB  |  💾 Storage: {laptop['storage']}GB\n"
            specs_line += f"   🖥️  Screen: {laptop['screen_resolution']}p  |  ⚡ Benchmark: {laptop['benchmark_score']}\n"
            specs_line += f"   🔌 Extra Slots: RAM={'✅' if laptop.get('ram_slot') else '❌'} | Storage={'✅' if laptop.get('storage_slot') else '❌'}\n\n"
            
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, specs_line)
            self.results_text.tag_add("specs", current_pos, self.results_text.index(tk.END))
            
            # Match score in red/orange
            score_line = f"   ⭐ Overall Match Score: {membership:.3f} ({membership*100:.1f}%)\n"
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, score_line)
            self.results_text.tag_add("score", current_pos, self.results_text.index(tk.END))
            
            # Individual scores
            individual_line = "   📊 Individual Scores: "
            individual_line += ", ".join([f"{k.replace('_', ' ').title()}: {v:.3f}" for k, v in individual.items()])
            individual_line += "\n"
            
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, individual_line)
            self.results_text.tag_add("specs", current_pos, self.results_text.index(tk.END))
            
            # Separator
            separator = "-"*70 + "\n\n"
            current_pos = self.results_text.index(tk.END)
            self.results_text.insert(tk.END, separator)
            self.results_text.tag_add("separator", current_pos, self.results_text.index(tk.END))
        
        # Scroll to top
        self.results_text.see('1.0')
