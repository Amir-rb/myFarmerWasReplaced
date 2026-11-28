# do random stuff here
from Movement import *
from Helper import *

# move_to(0,0)

# for x in range(world_size):
#     for y in range(world_size):
#         plant_cell(Entities.Bush)
#         move(North)
#     move(East)
    
# move_to(0,0)

# substance = world_size * 2**(num_unlocked(Unlocks.Mazes) - 1)
# use_item(Items.Weird_Substance, substance)
while True:
    num = random()
    if num >= 0.25:
        move(North)
    elif num >= 0.5:
        move(South)
    elif num >= 0.75:
        move(East)
    elif num >= 1:
        move(West)