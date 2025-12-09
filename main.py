"""
Main Application
Entry point for the Laptop Recommendation System
"""

import tkinter as tk
from tkinter import ttk
from database import LaptopDatabase
from fuzzy_functions import FuzzyMembershipFunctions
from admin_gui import AdminGUI
from user_gui import UserGUI


class LaptopRecommendationApp:
    """Main application class"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Laptop Recommendation System")
        self.root.geometry("500x400")
        
        # Initialize backend components
        self.database = LaptopDatabase()
        self.fuzzy_functions = FuzzyMembershipFunctions()
        
        # Setup UI
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the main user interface"""
        # Title
        title_frame = ttk.Frame(self.root)
        title_frame.pack(pady=30)
        
        title_label = ttk.Label(title_frame, 
                                text="💻 Laptop Recommendation System",
                                font=('Arial', 20, 'bold'))
        title_label.pack()
        
        subtitle_label = ttk.Label(title_frame,
                                text="Using Tahani Fuzzy Database Model",
                                font=('Arial', 12))
        subtitle_label.pack(pady=5)
        
        # Description
        desc_frame = ttk.Frame(self.root)
        desc_frame.pack(pady=20)
        
        description = ("Welcome to the Laptop Recommendation System!\n\n"
                    "This system uses fuzzy logic to help you find\n"
                    "the perfect laptop based on your preferences.")
        
        desc_label = ttk.Label(desc_frame, text=description, 
                                font=('Arial', 11), justify='center')
        desc_label.pack()
        
        # Buttons
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=30)
        
        user_button = ttk.Button(button_frame, 
                                text="🔍 Find Laptops (User Mode)",
                                command=self.open_user_interface,
                                width=30)
        user_button.pack(pady=10)
        
        admin_button = ttk.Button(button_frame,
                                text="⚙️ Admin Panel",
                                command=self.open_admin_interface,
                                width=30)
        admin_button.pack(pady=10)
        
        # Footer
        footer_frame = ttk.Frame(self.root)
        footer_frame.pack(side='bottom', pady=20)
        
        footer_label = ttk.Label(footer_frame,
                                text="Developed with Python & Tkinter",
                                font=('Arial', 9),
                                foreground='gray')
        footer_label.pack()
    
    def open_user_interface(self):
        """Open user interface for laptop search"""
        user_gui = UserGUI(self.root, self.database, self.fuzzy_functions)
        user_gui.show()
    
    def open_admin_interface(self):
        """Open admin interface for database management"""
        admin_gui = AdminGUI(self.root, self.database, self.fuzzy_functions)
        admin_gui.show()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()


def main():
    """Main entry point"""
    app = LaptopRecommendationApp()
    app.run()


if __name__ == "__main__":
    main()
