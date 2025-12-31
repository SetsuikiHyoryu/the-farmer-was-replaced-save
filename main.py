from actions import handle_harvest, plant_bush, plant_carrot, plant_tree

def work():
    if get_pos_x() <= 2:
        if get_pos_x() % 2 == 0 and get_pos_y() % 2 == 0:
            plant_tree()
        plant_bush()
    
    if get_pos_x() >= 4:
        plant_carrot()

    handle_harvest()

def clean():
    if get_ground_type() == Grounds.Soil:
        till()

    clear()

def loop(callback):
    callback()

    move(North)

    if get_pos_y() == 0:
        move(East)

while True:
    loop(work)
