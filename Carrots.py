from Movement import move_to
from Helper import *

clear()

def plant_row():
	for x in range(world_size):
		if get_ground_type() != Grounds.Soil:
			till()

		if get_water() < 0.25:
			Water()

		plant_cell(Entities.Carrot)
		move(East)

while True:
	for y in range(world_size):
		if not spawn_drone(plant_row): # pyright: ignore[reportUndefinedVariable]
			plant_row()
		
		move(North)

