from Movement import move_to
from Helper import *

clear()

def plant_row():
	for x in range(world_size):
		plant_cell(Entities.Grass)
		move(East)

while True:
	for y in range(world_size):
		spawn_drone(plant_row)
		move(North)

