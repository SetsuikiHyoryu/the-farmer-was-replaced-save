from actions import handle_harvest, plant_bush, plant_carrot

def work():
    if get_pos_x() == 1:
        plant_bush()
    
    if get_pos_x() >= 2:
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
