# North and south on map greater than or equals in size
# south and west on the map less than or equals to in size

# harvest at (0,0)

#size = measure()

#swap(direction)

from Helper import *
from Movement import *

# move to (0,0)
set_world_size(32)
move_to(0,0)



def plant_row():
	for y in range(world_size):
		if get_ground_type() != Grounds.Soil:
			till()
			
		
		if not get_entity_type() or get_entity_type() != Entities.Cactus:
			plant_cell(Entities.Cactus)
			
		move(North)

def sort_WtoE(a):
	move_to(0, a)
	
	for i in range(world_size - 1):
		swapped = False
		
		for j in range(world_size - i - 1):
			
			if measure() > measure(East):
				swap(East)
				swapped = True
			move(East)
			
		if not swapped:
			break
			
		move_to(0,a)

def sort_StoN(a):
	move_to(a, 0)
	
	for i in range(world_size -1):
		swapped = False
		
		for j in range(world_size - i - 1):
			if measure() > measure(North):
				swap(North)
				swapped = True
				
			move(North)
			
		if not swapped:
			break
		
		move_to(a, 0)
	

# main while area
#first planting 
while True:
	for x in range(world_size):
		
		if not spawn_drone(plant_row): # pyright: ignore[reportUndefinedVariable]
			plant_row()

		move(East)

	move_to(0,0)
	#sort row West => East
	for a in range(world_size):
		if not spawn_drone(sort_WtoE, a): # pyright: ignore[reportUndefinedVariable]
			sort_WtoE(a)
		move(North)
		
	move_to(0,0)

	while (True):
		if num_drones() == 1: # pyright: ignore[reportUndefinedVariable]
			break
		wait(4)
	
	#sort South => north
	for a in range(world_size):
		if not spawn_drone(sort_StoN, a): # pyright: ignore[reportUndefinedVariable]
			sort_StoN(a)
		move(East)

		
	move_to(0,0)

	while (True):
		
		wait(5)
		if num_drones() == 1: # pyright: ignore[reportUndefinedVariable]
			harvest()
			break