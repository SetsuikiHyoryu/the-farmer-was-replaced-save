def handle_harvest():
    if can_harvest():
        harvest()

def plant_bush():
    if get_entity_type() != Entities.Bush:
        plant(Entities.Bush)

def plant_carrot():
    if get_ground_type() != Grounds.Soil:
        till()
    plant(Entities.Carrot)
