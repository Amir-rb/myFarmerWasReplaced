#do trees with div (%) and is even

from Movement import move_to
from Helper import *

clear()
#variables
world_size = get_world_size()

# start procedure here
if get_ground_type() == Grounds.Grassland:
		clear()
else:
	move_to(0,0)


#functions
def plant_row():
	x = get_pos_x()
	
	for i in range(world_size):
		y = get_pos_y()
		
		if get_entity_type() == Entities.Grass:
			till()
		
		if is_even(x) == 0:
			if is_even(y) == 0:
				plant_cell(Entities.Tree)
				
			else:
				plant_cell(Entities.Bush)
				
		elif is_even(x) != 0:
			if is_even(y) != 0:
				plant_cell(Entities.Tree)
			else:
				plant_cell(Entities.Bush)
	
	
		move(North)

def row():
	for j in range(world_size):	

		if get_ground_type() == Grounds.Grassland:
			till()
			if not spawn_drone(plant_row): # pyright: ignore[reportUndefinedVariable]
				plant_row()

		entity = get_entity_type()
		harvest_cell(entity)
		move(North)



#first pass and plant
for i in range(world_size):
	if not spawn_drone(plant_row): # type: ignore
		plant_row()
	move(East)


# program loop
while True:
	move_to(0,0)

	for i in range(world_size):
		
		if not spawn_drone(row): # pyright: ignore[reportUndefinedVariable]
			row()

		move(East)