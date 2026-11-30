from Movement import *
from Helper import *
from Create import *


clear()
move_to(0,0)
for x in range(world_size):
	for y in range(world_size):
		plant_cell(Entities.Bush)
		move(North)
	move(East)
	
move_to(0,0)

while (True):
	for x in range(world_size):
		for y in range(world_size):
			entity = get_entity_type()
			harvest()
			plant(entity)
		
			use_item(Items.Fertilizer)
		
		
			move(North)
		
		move(East)