import re

# Problem 1
class Villager:
    def __init__(self, name, species, personality, catchphrase, neighbor=None):
        self.name = name
        self.species = species
        self.catchphrase = catchphrase
        self.personality = personality
        self.neighbor = neighbor
        self.furniture = []

    def greet_player(self, player_name):
        return f"{self.name}: Hey there, {player_name}! How's it going, {self.catchphrase}!"
    
    def set_catchphrase(self, new_catchphrase):
        if len(new_catchphrase) >= 20 or not re.match(r"^[a-zA-Z ]+$", new_catchphrase):
            print("Invalid catchphrase")
        else:
            self.catchphrase = new_catchphrase
            print("Catchphrase updated")

    def add_item(self, item_name):
        valid_items = {"acoustic guitar", "ironwood kitchenette", "rattan armchair", "kotatsu", "cacao tree"}
        if item_name in valid_items:
            self.furniture.append(item_name)

    def print_inventory(self):
        inventory = {}
        for item in self.furniture:
            if not inventory.get(item):
                inventory[item] = 1 # inventory.update({item : 1})
            else:
                inventory[item] += 1
        
        if not inventory:
            print("Inventory empty")
        else: 
            print(inventory)

def of_personality_type(townies, personality_type):
    names = []
    for villager in townies:
        if villager.personality == personality_type:
            names.append(villager.name)
    return names

def message_received(start_villager, target_villager):
    if start_villager.neighbor == None:
        return False
    
    start = start_villager
    while start.neighbor != None:
        if start.neighbor == target_villager:
            return True
        start = start.neighbor
    
    return False


# Instantiate your villager here
# apollo = Villager("Apollo", "Eagle", "pah")

# print(apollo.name)  
# print(apollo.species)  
# print(apollo.catchphrase) 
# print(apollo.furniture) 

# bones = Villager("Bones", "Dog", "yip yip")
# print(bones.greet_player("Adhik"))

# bones.catchphrase = "ruff it up"
# print(bones.greet_player("Samia"))

# alice = Villager("Alice", "Koala", "guvnor")

# alice.set_catchphrase("sweet dreams")
# print(alice.catchphrase)
# alice.set_catchphrase("#?!")
# print(alice.catchphrase)

# alice = Villager("Alice", "Koala", "guvnor")
# print(alice.furniture)

# alice.add_item("acoustic guitar")
# print(alice.furniture)

# alice.add_item("cacao tree")
# print(alice.furniture)

# alice.add_item("nintendo switch")
# print(alice.furniture)

# alice = Villager("Alice", "Koala", "guvnor")

# alice.print_inventory()

# alice.furniture = ["acoustic guitar", "ironwood kitchenette", "kotatsu", "kotatsu"]
# alice.print_inventory()
# isabelle = Villager("Isabelle", "Dog", "Normal", "what's up?")
# bob = Villager("Bob", "Cat", "Lazy", "pthhhpth")
# stitches = Villager("Stitches", "Cub", "Lazy", "stuffin'")

# print(of_personality_type([isabelle, bob, stitches], "Lazy"))
# print(of_personality_type([isabelle, bob, stitches], "Cranky"))

# isabelle = Villager("Isabelle", "Dog", "Normal", "what's up?")
# tom_nook = Villager("Tom Nook", "Raccoon", "Cranky", "yes, yes")
# kk_slider = Villager("K.K. Slider", "Dog", "Lazy", "dig it")
# jj_slider = Villager("J.J. Slider", "Cat", "Lazy", "dig it")
# isabelle.neighbor = tom_nook
# tom_nook.neighbor = kk_slider

# print(message_received(isabelle, kk_slider))
# print(message_received(kk_slider, isabelle))
# print(message_received(isabelle, jj_slider))

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

linkedList = LinkedList()


tom_nook = Node("Tom Nook")
tommy = Node("Tommy") 
tom_nook.next = tommy 
print(tom_nook.value) 
print(tom_nook.next.value) 
print(tommy.value) 
print(tommy.next) 