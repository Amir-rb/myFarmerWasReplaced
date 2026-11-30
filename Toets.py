from Helper import *
from Movement import *


clear()

def plant_row():
	for y in range(world_size):
		if get_ground_type() != Grounds.Soil:
			till()
			
		
		if not get_entity_type() or get_entity_type() != Entities.Cactus:
			plant_cell(Entities.Cactus)
			
		move(North)

# main while area
#first planting 

for x in range(world_size):
	if num_drones() != max_drones(): # pyright: ignore[reportUndefinedVariable]
		spawn_drone(plant_row)# pyright: ignore[reportUndefinedVariable]
	move(East)

	if x == 31:
		move_to((world_size - 1), 0)
		spawn_drone(plant_row)# pyright: ignore[reportUndefinedVariable]