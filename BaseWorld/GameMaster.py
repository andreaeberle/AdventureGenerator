"""
GameMaster class.
"""

import os
import json
from .WorldManager import *
from .CharacterManager import *
from .hex_translations import *

class GameMaster:
    
    def __init__(self):
        
        self.master_folder_path = "/Users/ame94/.spyder-py3/AdventureGenerator"
        
    def startNewWorld(self):
        
        # Identify loadable worlds and select one.
        root, dirs, files = os.walk(self.master_folder_path).__next__()

        for folder in dirs:
            if folder == "BaseWorld" or folder == "__pycache__":
                dirs.remove(folder)
        
        self.world_choice = "WorldPrimera" # For now, this is hard coded.
        
        self.all_race_dicts = self.readWorldData("Races")
        
        self.all_biome_dicts = self.readWorldData("Biomes")
        
        self.all_flora_dicts = self.readWorldData("Flora")
        
        self.all_fauna_dicts = self.readWorldData("Fauna")
                
        # Initialize all Managers
        self.oWorldManager = WorldManager(self.all_race_dicts, 
                                          self.all_biome_dicts,
                                          self.all_flora_dicts,
                                          self.all_fauna_dicts)
        self.oCharacterManager = CharacterManager(self.all_race_dicts)
        
        self.oWorldManager.createWorld() 
        
    def readWorldData(self, category): # Read data from .json files for a given worldbuiling category
        
        all_options = []
        
        module_dir = os.path.abspath("/Users/ame94/.spyder-py3/AdventureGenerator/" +
                                     self.world_choice + "/" + category) # Establish path to relevant folder.
                
        try:
            root, dirs, files = os.walk(module_dir).__next__() # Split out all race .json files in folder.
            
        except StopIteration:
            return print("Iteration complete.")
        
        for file in files: # Transfer each .json file into a dictionary and append to all_options list
            fname = os.path.join(root,file)
            with open(fname,'r') as file:
                data = json.load(file)
            all_options.append(data)
        
        return all_options
    
    def showMap(self, view):
        if view == "random hex":
            random_hex = self.oWorldManager.pickRandomHex()
            highlighted_hexes = []
            highlighted_hexes.append(random_hex)
            self.oWorldManager.showMap(view, highlighted_hexes)
        else:
            self.oWorldManager.showMap(view)            
    
    def startAdventure(self):
        
        # Choose adventure type
        adventure_choice = ""
        
        while adventure_choice == "":
            print("Adventure Options:")
            print("""1) Mission-Oriented Campaign
                  The main character starts in a random location in the world
                  and has a random world landmark location chosen as their goal.""")
            print("""2) Cultural Exploration
                  The main character starts in a random civilized landmark hex
                  and has a profession that would allow you to learn more about
                  the political, social, economic, religious, and/or academic
                  landscape.""")
            print("""3) World Exploration
                  The main character starts in a random civilized landmark hex
                  and has a profession that would require them to travel frequently.""")
            print("""4) World Attributes Exploration
                  The main character starts in a random location in the world
                  and has a profession that would allow you to learn more about
                  what kinds of resources and items exist in the world.
                  """)
            adventure_choice = input("Which adventure would you like? Enter number: ")
            
            if adventure_choice == "1":
                # Create a main character.
                self.oCharacterManager.createCharacter()
                # Establish where the main character's home is and where they
                # want to go.
                response = "n"
                while response == "n":
                    starting_hex = self.oWorldManager.pickRandomHex()
                    goal_hex = self.oWorldManager.pickRandomHex(landmark=True)
                    self.oWorldManager.showMap("start adventure", [starting_hex,goal_hex])
                    # Print information about the goal landmark
                    print("This is where info about the goal hex would appear.")
                    response = input("Are you happy with these selections? Enter 'y' or 'n': ").lower()
                    while response != "y" and response != "n":
                        print("Not a valid input. Please enter 'y' or 'n':")
                        response = input("Are you happy with these selections? Enter 'y' or 'n': ").lower()
                
            elif adventure_choice == "2":
                # Present profession options
                response = "n"
                while response == "n":
                    starting_hex = self.oWorldManager.pickRandomHex(landmark=True)
                    self.oWorldManager.showMap("start adventure", [starting_hex])
                    response = input("Are you happy with this selection? Enter 'y' or 'n': ").lower()
                    while response != "y" and response != "n":
                        print("Not a valid input. Please enter 'y' or 'n':")
                        response = input("Are you happy with this selection? Enter 'y' or 'n': ").lower()
                
            elif adventure_choice == "3":
                # Present profession options
                response = "n"
                while response == "n":
                    starting_hex = self.oWorldManager.pickRandomHex(landmark=True)
                    self.oWorldManager.showMap("start adventure", [starting_hex])
                    response = input("Are you happy with this selection? Enter 'y' or 'n': ").lower()
                    while response != "y" and response != "n":
                        print("Not a valid input. Please enter 'y' or 'n':")
                        response = input("Are you happy with this selection? Enter 'y' or 'n': ").lower()
                
            elif adventure_choice == "4":
                # Create a main character.
                self.oCharacterManager.createCharacter()
                # Establish where the main character's home is
                response = "n"
                while response == "n":
                    starting_hex = self.oWorldManager.pickRandomHex()
                    self.oWorldManager.showMap("start adventure", [starting_hex])
                    response = input("Are you happy with this selections? Enter 'y' or 'n': ").lower()
                    while response != "y" and response != "n":
                        print("Not a valid input. Please enter 'y' or 'n':")
                        response = input("Are you happy with this selection? Enter 'y' or 'n': ").lower()
                
            else:
                print("Not a valid input. Please enter one of the numbers provided below:")
                adventure_choice = ""
                
            # Zooming in on the starting hex to pinpoint where the main character
            # lives.
            zoom_info = self.oWorldManager.zoomIn(starting_hex)
            for index in zoom_info:
                print(index)
            region_hex_df,world_hex_df = region_hexes(zoom_info)
            print(region_hex_df)
            
            # Extract x and y coordinates of region hexes from the data frame
            # and add them to a list of (x, y) tuples.
            
            highlighted_hexes = []
            
            for i in range(len(region_hex_df)):
                entry = region_hex_df.iloc[i]
                x,y = entry['x'],entry['y']
                
                highlighted_hexes.append((x,y))
            
            self.oWorldManager.showMap("region hex zoom", highlighted_hexes)
            
