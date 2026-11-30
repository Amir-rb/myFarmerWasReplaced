# do random stuff here
from Movement import *
from Helper import *
from __builtins__ import *


#vars
dic = [North, East, South, West]
index = 0

# move_to(0,0)

# for x in range(world_size):
#     for y in range(world_size):
#         plant_cell(Entities.Bush)
#         move(North)
#     move(East)
	
# move_to(0,0)

substance = world_size * 2**(num_unlocked(Unlocks.Mazes) - 1)
use_item(Items.Weird_Substance, substance)

#check if can move in direction
def valid_move(arr):
	if not can_move(arr):
		return False

	return True

#go left 
def go_left(arr):
	arr = (arr - 1) % 4
	
	if valid_move(dic[arr]):	
		move(dic[arr])

#go relative straight 
def go_straight(arr):
	arr = arr % 4
	if valid_move(dic[arr]):	
		move(dic[arr])

#go right
def go_right(arr):
	arr = (arr + 1) % 4
	if valid_move(dic[arr]):	
		move(dic[arr])

#go back
def go_back(arr):
	arr = (arr + 2) % 4
	if valid_move(dic[arr]):	
		move(dic[arr])

go_left(index)
# go_right(index)
# go_straight(index)
# go_back(index)