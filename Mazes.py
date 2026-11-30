# do random stuff here
from Movement import *
from Helper import *
from Create import *
from __builtins__ import *


#vars
dic = [North, East, South, West]
index = 0

# Create_Maze()

#check if can move in direction
def valid_move(arr):
	if not can_move(arr):
		return False

	return True

# main program

while (True):
	
	if get_entity_type() == Entities.Treasure:
		harvest()
		Create_Maze()
	
	if valid_move(dic[(index - 1) % 4]): 	#left
		index = (index - 1) % 4
		move(dic[index])

	elif valid_move(dic[(index) % 4]): # straight
		index = (index) % 4
		move(dic[index])

	elif valid_move(dic[(index + 1) % 4]): #right
		index = (index + 1) % 4
		move(dic[index])

	elif valid_move(dic[(index + 2) % 4]): #back
		index = (index + 2) % 4
		move(dic[index])
