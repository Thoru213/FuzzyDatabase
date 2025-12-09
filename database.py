"""
Database Module
Handles all database operations for the Laptop Recommendation System
All computations implemented manually without external libraries
"""

import json
import os
from typing import List, Dict, Optional


class LaptopDatabase:
    """Manages laptop database operations with JSON storage"""
    
    def __init__(self, db_file: str = "laptops.json"):
        self.db_file = db_file
        self.laptops = []
        self.load_database()
    
    def load_database(self):
        """Load database from JSON file"""
        if os.path.exists(self.db_file):
            try:
                with open(self.db_file, 'r') as f:
                    self.laptops = json.load(f)
            except Exception as e:
                print(f"Error loading database: {e}")
                self.laptops = []
        else:
            self.initialize_sample_data()
    
    def save_database(self):
        """Save database to JSON file"""
        try:
            with open(self.db_file, 'w') as f:
                json.dump(self.laptops, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving database: {e}")
            return False
    
    def initialize_sample_data(self):
        """Initialize database with sample laptop data"""
        self.laptops = [
            {
                "id": 1,
                "brand": "Dell",
                "processor": "Intel i5-1135G7",
                "price": 10200000,
                "ram": 8,
                "storage": 256,
                "screen_resolution": 1920,
                "benchmark_score": 7500,
                "ram_slot": True,
                "storage_slot": True
            },
            {
                "id": 2,
                "brand": "HP",
                "processor": "AMD Ryzen 5 5500U",
                "price": 11000000,
                "ram": 16,
                "storage": 512,
                "screen_resolution": 1920,
                "benchmark_score": 8200,
                "ram_slot": False,
                "storage_slot": True
            },
            {
                "id": 3,
                "brand": "Lenovo",
                "processor": "Intel i7-1165G7",
                "price": 18800000,
                "ram": 16,
                "storage": 512,
                "screen_resolution": 2560,
                "benchmark_score": 9500,
                "ram_slot": True,
                "storage_slot": False
            },
            {
                "id": 4,
                "brand": "ASUS",
                "processor": "AMD Ryzen 7 5800H",
                "price": 23500000,
                "ram": 32,
                "storage": 1024,
                "screen_resolution": 2560,
                "benchmark_score": 12000,
                "ram_slot": True,
                "storage_slot": True
            },
            {
                "id": 5,
                "brand": "Acer",
                "processor": "Intel i3-1115G4",
                "price": 7000000,
                "ram": 4,
                "storage": 128,
                "screen_resolution": 1366,
                "benchmark_score": 5000,
                "ram_slot": False,
                "storage_slot": False
            },
            {
                "id": 6,
                "brand": "MSI",
                "processor": "Intel i9-11900H",
                "price": 34500000,
                "ram": 32,
                "storage": 2048,
                "screen_resolution": 3840,
                "benchmark_score": 15000,
                "ram_slot": True,
                "storage_slot": True
            },
            {
                "id": 7,
                "brand": "Apple",
                "processor": "M1",
                "price": 28200000,
                "ram": 16,
                "storage": 512,
                "screen_resolution": 2560,
                "benchmark_score": 11000,
                "ram_slot": False,
                "storage_slot": False
            },
            {
                "id": 8,
                "brand": "Samsung",
                "processor": "Intel i5-1135G7",
                "price": 14100000,
                "ram": 8,
                "storage": 256,
                "screen_resolution": 1920,
                "benchmark_score": 7800,
                "ram_slot": True,
                "storage_slot": True
            }
        ]
        self.save_database()
    
    def create(self, laptop: Dict) -> bool:
        """Create a new laptop entry"""
        # Generate new ID - manual implementation
        if self.laptops:
            new_id = self.laptops[0]['id']
            for laptop_item in self.laptops:
                if laptop_item['id'] > new_id:
                    new_id = laptop_item['id']
            new_id += 1
        else:
            new_id = 1
        
        laptop['id'] = new_id
        self.laptops.append(laptop)
        return self.save_database()
    
    def read_all(self) -> List[Dict]:
        """Read all laptop entries"""
        return self.laptops
    
    def read_by_id(self, laptop_id: int) -> Optional[Dict]:
        """Read a specific laptop by ID"""
        for laptop in self.laptops:
            if laptop['id'] == laptop_id:
                return laptop
        return None
    
    def update(self, laptop_id: int, updated_data: Dict) -> bool:
        """Update an existing laptop entry"""
        for i, laptop in enumerate(self.laptops):
            if laptop['id'] == laptop_id:
                updated_data['id'] = laptop_id
                self.laptops[i] = updated_data
                return self.save_database()
        return False
    
    def delete(self, laptop_id: int) -> bool:
        """Delete a laptop entry"""
        for i, laptop in enumerate(self.laptops):
            if laptop['id'] == laptop_id:
                del self.laptops[i]
                return self.save_database()
        return False
    
    def get_attribute_range(self, attribute: str) -> tuple:
        """Get min and max values for a numeric attribute - manual implementation"""
        values = [laptop[attribute] for laptop in self.laptops if attribute in laptop]
        if values:
            # Manual min/max calculation
            min_val = values[0]
            max_val = values[0]
            for val in values[1:]:
                if val < min_val:
                    min_val = val
                if val > max_val:
                    max_val = val
            return min_val, max_val
        return 0, 0
