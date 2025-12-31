def handle_harvest():
    if can_harvest():
        harvest()

def plant_bush():
    handle_harvest()
    plant(Entities.Bush)

def plant_tree():
    handle_harvest()
    plant(Entities.Tree)

def plant_carrot():
    if get_ground_type() != Grounds.Soil:
        till()
    plant(Entities.Carrot)
