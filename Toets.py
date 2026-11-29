# do random stuff here
from Movement import *
from Helper import *
from __builtins__ import *


#vars
dic = [North, East, South, West]
index = 0

move_to(15,15)

# # for x in range(world_size):
# #     for y in range(world_size):
# #         plant_cell(Entities.Bush)
# #         move(North)
# #     move(East)
	
# move_to(0,0)

# substance = world_size * 2**(num_unlocked(Unlocks.Mazes) - 1)
# use_item(Items.Weird_Substance, substance)

#check if can move in direction
def valid_move(arr):
	if not can_move(arr):
		return False

	return True

# solution Turn left
index = (index - 1) % 4
print(valid_move(dic[index]))
move(dic[index])

#go left again
index = (index - 1) % 4
print(valid_move(dic[index]))
move(dic[index])
