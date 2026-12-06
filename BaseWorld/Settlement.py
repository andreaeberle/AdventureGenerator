# -*- coding: utf-8 -*-
"""
Settlement Class
"""

class Settlement:
    
    def __init__(self, location, settlement_type, population, age, 
                 dominion_fealty, area_conflicts):
        
        # Dict to hold location of settlement at different hex levels.
        # Keys are hex level, values are the hex objects.
        self.location = {}
        # Not sure yet how the Settlement Manager is going to pass the location 
        # to the Settlement upon creation
        
        self.population = population
        self.settlement_type = settlement_type
        self.age = age
        self.dominion_fealty = dominion_fealty
        self.area_conflicts = area_conflicts
        
        # A list that will hold all the characters generated in this settlement.
        self.residents = []
        
    def printSettlementDetail(self):
        print(f"""This settlement is a(n) {self.settlement_type} with a population
              of {self.population}. It is a {self.age} settlement and its dominion
              fealty status is {self.dominion_fealty}. It has the following area
              conflicts: {self.area_conflicts}.""")