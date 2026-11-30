from Helper import *
from Movement import *

move_to(0,0)
#vars
world_size = get_world_size()

def plant_row():
	for x in range(world_size):
		plant_cell(Entities.Bush)
		use_item(Items.Fertilizer)
		move(East)

while True:
	for y in range(world_size):
		if not spawn_drone(plant_row): # pyright: ignore[reportUndefinedVariable]
			plant_row()
		
		move(North)