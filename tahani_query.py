"""
Tahani Fuzzy Query Engine
Implements the Tahani fuzzy database model for querying laptops
All computations implemented manually without external libraries
"""

from typing import List, Dict, Optional
from database import LaptopDatabase
from fuzzy_functions import FuzzyMembershipFunctions


class TahaniFuzzyQuery:
    """Implements Tahani fuzzy query model for laptop recommendations"""
    
    def __init__(self, database: LaptopDatabase, fuzzy_functions: FuzzyMembershipFunctions):
        self.database = database
        self.fuzzy_functions = fuzzy_functions
    
    def query(self, criteria: Dict, operator: str = "AND", 
              extra_filters: Optional[Dict] = None) -> List[Dict]:
        """
        Execute Tahani fuzzy query
        
        Args:
            criteria: Dictionary of {attribute: fuzzy_set} pairs
                     e.g., {"price": "cheap", "ram": "large"}
            operator: "AND" for intersection (min) or "OR" for union (max)
            extra_filters: Dictionary of exact match filters
                          e.g., {"ram_slot": True, "processor_type": "Intel"}
        
        Returns:
            List of laptops with membership degrees, sorted by relevance
        """
        results = []
        laptops = self.database.read_all()
        
        for laptop in laptops:
            # Apply exact match filters first
            if extra_filters:
                if not self._apply_exact_filters(laptop, extra_filters):
                    continue
            
            # Calculate fuzzy membership degrees
            membership_degrees = []
            
            for attribute, fuzzy_set in criteria.items():
                if attribute in laptop:
                    value = laptop[attribute]
                    membership = self.fuzzy_functions.get_membership_value(
                        attribute, fuzzy_set, value
                    )
                    membership_degrees.append(membership)
            
            # Calculate overall membership based on operator
            if membership_degrees:
                if operator.upper() == "AND":
                    # AND operator: take minimum (intersection) - manual implementation
                    overall_membership = membership_degrees[0]
                    for degree in membership_degrees[1:]:
                        if degree < overall_membership:
                            overall_membership = degree
                else:  # OR
                    # OR operator: take maximum (union) - manual implementation
                    overall_membership = membership_degrees[0]
                    for degree in membership_degrees[1:]:
                        if degree > overall_membership:
                            overall_membership = degree
                
                # Only include laptops with non-zero membership
                if overall_membership > 0:
                    result = {
                        "laptop": laptop,
                        "membership_degree": overall_membership,
                        "individual_memberships": dict(zip(criteria.keys(), membership_degrees))
                    }
                    results.append(result)
        
        # Sort by membership degree in descending order - manual bubble sort implementation
        n = len(results)
        for i in range(n):
            for j in range(0, n-i-1):
                if results[j]['membership_degree'] < results[j+1]['membership_degree']:
                    # Swap
                    results[j], results[j+1] = results[j+1], results[j]
        
        return results
    
    def _apply_exact_filters(self, laptop: Dict, filters: Dict) -> bool:
        """
        Apply exact match filters to a laptop
        Returns True if laptop matches all filters
        """
        for key, value in filters.items():
            if key == "processor_type":
                # Special handling for processor type (Intel/AMD)
                processor = laptop.get("processor", "").lower()
                if value.lower() == "intel" and "intel" not in processor:
                    return False
                if value.lower() == "amd" and "amd" not in processor:
                    return False
            elif key in laptop:
                # Direct comparison for boolean and other fields
                if laptop[key] != value:
                    return False
            else:
                # If key doesn't exist in laptop, filter fails
                return False
        
        return True
    
    def get_recommendations(self, criteria: Dict, operator: str = "AND",
                           extra_filters: Optional[Dict] = None,
                           top_n: int = 10) -> List[Dict]:
        """
        Get top N laptop recommendations based on fuzzy query
        
        Args:
            criteria: Fuzzy query criteria
            operator: "AND" or "OR"
            extra_filters: Exact match filters
            top_n: Number of top recommendations to return
        
        Returns:
            List of top N recommended laptops with scores
        """
        results = self.query(criteria, operator, extra_filters)
        return results[:top_n]
    
    def format_recommendation(self, result: Dict) -> str:
        """
        Format a recommendation result for display
        """
        laptop = result['laptop']
        membership = result['membership_degree']
        individual = result['individual_memberships']
        
        output = f"\n{laptop['brand']} - {laptop['processor']}\n"
        output += f"  Price: Rp {laptop['price']:,.0f}\n"
        output += f"  RAM: {laptop['ram']}GB | Storage: {laptop['storage']}GB\n"
        output += f"  Resolution: {laptop['screen_resolution']}p\n"
        output += f"  Benchmark: {laptop['benchmark_score']}\n"
        output += f"  Extra RAM Slot: {'Yes' if laptop.get('ram_slot') else 'No'}\n"
        output += f"  Extra Storage Slot: {'Yes' if laptop.get('storage_slot') else 'No'}\n"
        output += f"\n  Overall Match Score: {membership:.3f}\n"
        output += f"  Individual Scores: {', '.join([f'{k}: {v:.3f}' for k, v in individual.items()])}\n"
        output += "-" * 60
        
        return output
    
    def explain_query(self, criteria: Dict, operator: str) -> str:
        """
        Generate a human-readable explanation of the query
        """
        explanation = "Looking for laptops with:\n"
        
        for attribute, fuzzy_set in criteria.items():
            explanation += f"  - {attribute.replace('_', ' ').title()}: {fuzzy_set.title()}\n"
        
        explanation += f"\nUsing {operator} logic: "
        if operator.upper() == "AND":
            explanation += "Laptops must satisfy ALL criteria reasonably well."
        else:
            explanation += "Laptops must satisfy AT LEAST ONE criterion well."
        
        return explanation
