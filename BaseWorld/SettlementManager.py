# -*- coding: utf-8 -*-
"""
Settlement Manager Class. 
"""

import numpy as np

from .Settlement import *

class SettlementManager:
    
    def __init__(self):
        
        # Options
        self.settlement_population_ranges = {"megacity": [60000, 500001],
                                       "city": [10000, 60000],
                                       "large town": [7500, 10000],
                                       "town": [5000, 7500],
                                       "small town": [1000, 5000],
                                       "large village": [400, 1000],
                                       "village": [200, 400],
                                       "small village": [50, 200],
                                       "hamlet": [2, 51],
                                       "camp": [1, 101],
                                       "isolated dwelling": [1, 11]}
        # !!! NOTE: Isolated dwellings shouldn't need to have the population 
        # size predetermined.
        
        self.age_options = ["newly established", "growing", "stable", "declining"]
        
        self.settlement_types = list(self.settlement_population_ranges.keys())
        
        # A list to contain all settlements created
        self.settlements = []
        
    def createSettlement(self, location, area_conflicts, 
                         dominion_incorporation_status, 
                         settlement_type=None, population=None, age=None, 
                         dominion_fealty=None):
        
        # Setting settlement type
        if settlement_type is None:
            settlement_type = np.random.choice(self.settlement_types)
            
        # Setting population
        if population is None:
            population_range = self.settlement_population_ranges[settlement_type]
            population = np.random.randint(population_range[0], 
                                           population_range[1])
            
        # Setting age
        if age is None:
            roll = np.random.randint(1,101)
            if roll <=10:
                age = "newly established"
            elif 10 < roll <= 30:
                age = "growing"
            elif 30 < roll <= 80:
                age = "stable"
            else:
                age = "declining"    
            
        # Setting dominion fealty
        
        if dominion_incorporation_status == "none":
            dominion_fealty = "independent"
        
        elif dominion_incorporation_status == "recently incorporated":
            dominion_fealty = "recently incorporated"
        else:
            dominion_fealty = "fully assimilated"
            
        if "revolt" in area_conflicts:
            chance = np.random.randint(0,2)
            if chance == 0:
                dominion_fealty = "revolt"
        
        new_settlement = Settlement(location, settlement_type, population, age, 
                                    dominion_fealty, area_conflicts)
        
        new_settlement.printSettlementDetail()
        
        self.settlements.append(new_settlement)