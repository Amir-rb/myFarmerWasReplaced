# imports
from Movement import *
from Helper import *

def Create_Maze():
	clear()
	move_to(0,0)
	plant(Entities.Bush)

	substance = world_size * 2**(num_unlocked(Unlocks.Mazes) - 1)
	use_item(Items.Weird_Substance, substance)