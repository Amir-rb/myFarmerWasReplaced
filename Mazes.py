# do random stuff here
from Movement import *
from Helper import *
from Create import *
from __builtins__ import *


#vars
dic = [North, East, South, West]
left_index = 0
right_index = 0

Create_Maze()

#check if can move in direction
def valid_move(arr):
	if not can_move(arr): # pyright: ignore[reportUndefinedVariable]
		return False

	return True

# main program

def keep_left():
	global left_index
	if get_entity_type() == Entities.Treasure:
		harvest()
		Create_Maze()
	
	if valid_move(dic[(left_index - 1) % 4]): 	#left
		left_index = (left_index - 1) % 4
		move(dic[left_index])

	elif valid_move(dic[(left_index) % 4]): # straight
		left_index = (left_index) % 4
		move(dic[left_index])

	elif valid_move(dic[(left_index + 1) % 4]): #right
		left_index = (left_index + 1) % 4
		move(dic[left_index])

	elif valid_move(dic[(left_index + 2) % 4]): #back
		left_index = (left_index + 2) % 4
		move(dic[left_index])


# def keep_right():
# 	global right_index
# 	if get_entity_type() == Entities.Treasure:
# 		harvest()
# 		Create_Maze()

# 	if valid_move(dic[(right_index + 1) % 4]): 	#right
# 		right_index = (right_index + 1) % 4
# 		move(dic[right_index])
	
# 	elif valid_move(dic[(right_index) % 4]): # straight
# 		right_index = (right_index) % 4
# 		move(dic[right_index])
	
# 	elif valid_move(dic[(right_index - 1) % 4]): #left
# 		right_index = (right_index - 1) % 4
# 		move(dic[right_index])
	
# 	elif valid_move(dic[(right_index + 2) % 4]): #back
# 		right_index = (right_index + 2) % 4
# 		move(dic[right_index])

# def right():
#     while (True):
#         keep_right()

while (True):
	keep_left()
	# spawn_drone(right)