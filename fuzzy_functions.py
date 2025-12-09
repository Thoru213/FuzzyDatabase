"""
Fuzzy Membership Functions Module
Implements various fuzzy membership functions with configurable parameters
All computations implemented manually without external libraries
"""

import json
import os
from typing import Dict, Callable


class FuzzyMembershipFunctions:
    """Manages fuzzy membership function configurations"""
    
    def __init__(self, config_file: str = "fuzzy_config.json"):
        self.config_file = config_file
        self.config = {}
        self.load_config()
    
    def load_config(self):
        """Load fuzzy membership function configurations"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    self.config = json.load(f)
            except Exception as e:
                print(f"Error loading config: {e}")
                self.initialize_default_config()
        else:
            self.initialize_default_config()
    
    def save_config(self):
        """Save fuzzy membership function configurations"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            return True
        except Exception as e:
            print(f"Error saving config: {e}")
            return False
    
    def initialize_default_config(self):
        """Initialize default fuzzy membership function configurations"""
        self.config = {
            "price": {
                "cheap": {
                    "type": "trapezoidal",
                    "params": [0, 0, 9500000, 12500000]
                },
                "medium": {
                    "type": "triangular",
                    "params": [9500000, 15500000, 22000000]
                },
                "expensive": {
                    "type": "trapezoidal",
                    "params": [19000000, 25000000, 47000000, 47000000]
                }
            },
            "ram": {
                "small": {
                    "type": "trapezoidal",
                    "params": [0, 0, 6, 10]
                },
                "medium": {
                    "type": "triangular",
                    "params": [8, 12, 18]
                },
                "large": {
                    "type": "trapezoidal",
                    "params": [16, 24, 64, 64]
                }
            },
            "storage": {
                "small": {
                    "type": "trapezoidal",
                    "params": [0, 0, 200, 300]
                },
                "medium": {
                    "type": "triangular",
                    "params": [256, 512, 768]
                },
                "large": {
                    "type": "trapezoidal",
                    "params": [512, 1024, 4096, 4096]
                }
            },
            "screen_resolution": {
                "low": {
                    "type": "trapezoidal",
                    "params": [0, 0, 1366, 1600]
                },
                "medium": {
                    "type": "triangular",
                    "params": [1600, 1920, 2560]
                },
                "high": {
                    "type": "trapezoidal",
                    "params": [2560, 3840, 7680, 7680]
                }
            },
            "benchmark_score": {
                "low": {
                    "type": "trapezoidal",
                    "params": [0, 0, 6000, 8000]
                },
                "medium": {
                    "type": "triangular",
                    "params": [7000, 9000, 11000]
                },
                "high": {
                    "type": "trapezoidal",
                    "params": [10000, 12000, 20000, 20000]
                }
            }
        }
        self.save_config()
    
    @staticmethod
    def triangular(x: float, a: float, b: float, c: float) -> float:
        """
        Triangular membership function
        a: left point, b: peak, c: right point
        """
        if x <= a or x >= c:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x < c:
            return (c - x) / (c - b)
        return 0.0
    
    @staticmethod
    def trapezoidal(x: float, a: float, b: float, c: float, d: float) -> float:
        """
        Trapezoidal membership function
        a: left foot, b: left shoulder, c: right shoulder, d: right foot
        """
        if x <= a or x >= d:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a) if b != a else 1.0
        elif b < x < c:
            return 1.0
        elif c <= x < d:
            return (d - x) / (d - c) if d != c else 1.0
        return 0.0
    
    @staticmethod
    def manual_exp(x: float) -> float:
        """
        Manual implementation of exponential function using Taylor series
        e^x = 1 + x + x^2/2! + x^3/3! + x^4/4! + ...
        """
        result = 1.0
        term = 1.0
        for i in range(1, 100):  # 100 iterations for precision
            term *= x / i
            result += term
            if abs(term) < 1e-10:  # Convergence check
                break
        return result
    
    @staticmethod
    def gaussian(x: float, mean: float, std_dev: float) -> float:
        """
        Gaussian membership function
        mean: center of the curve
        std_dev: standard deviation
        """
        if std_dev == 0:
            return 1.0 if x == mean else 0.0
        exponent = -((x - mean) ** 2) / (2 * (std_dev ** 2))
        return FuzzyMembershipFunctions.manual_exp(exponent)
    
    def get_membership_value(self, attribute: str, fuzzy_set: str, value: float) -> float:
        """
        Calculate membership value for a given attribute, fuzzy set, and value
        """
        if attribute not in self.config:
            return 0.0
        
        if fuzzy_set not in self.config[attribute]:
            return 0.0
        
        func_config = self.config[attribute][fuzzy_set]
        func_type = func_config['type']
        params = func_config['params']
        
        if func_type == 'triangular':
            if len(params) >= 3:
                return self.triangular(value, params[0], params[1], params[2])
        elif func_type == 'trapezoidal':
            if len(params) >= 4:
                return self.trapezoidal(value, params[0], params[1], params[2], params[3])
        elif func_type == 'gaussian':
            if len(params) >= 2:
                return self.gaussian(value, params[0], params[1])
        
        return 0.0
    
    def update_membership_function(self, attribute: str, fuzzy_set: str, 
                                   func_type: str, params: list) -> bool:
        """Update a specific membership function configuration"""
        if attribute not in self.config:
            self.config[attribute] = {}
        
        self.config[attribute][fuzzy_set] = {
            "type": func_type,
            "params": params
        }
        
        return self.save_config()
    
    def get_all_fuzzy_sets(self) -> Dict:
        """Get all configured fuzzy sets organized by attribute"""
        fuzzy_sets = {}
        for attribute, sets in self.config.items():
            fuzzy_sets[attribute] = list(sets.keys())
        return fuzzy_sets
    
    def get_function_config(self, attribute: str, fuzzy_set: str) -> Dict:
        """Get configuration for a specific fuzzy membership function"""
        if attribute in self.config and fuzzy_set in self.config[attribute]:
            return self.config[attribute][fuzzy_set]
        return {}
