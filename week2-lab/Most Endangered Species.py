'''
Understand: 
1. List of endangered species stored in dictionaries
2. Need to show the species with the lowest population

Planning:
1. endangered_species variable 
2. loop through the list until we find the lowest population
3. return the name of the lowest population 

Implementation:


'''
def most_endangered(species_list):
    min_population = species_list[0]["population"]
    name = species_list[0]["name"]

    for species in species_list:
        if species["population"] < min_population:
            min_population = species["population"]
            name = species["name"]

    return name   
    
    
   
   
species_list = [
    {"name": "Amur Leopard",
     "habitat": "Temperate forests",
     "population": 84
    },
    {"name": "Javan Rhino",
     "habitat": "Tropical forests",
     "population": 72
    },
    {"name": "Vaquita",
     "habitat": "Marine",
     "population": 10
    }
]

print(most_endangered(species_list))




"""
Understand: 


"""

