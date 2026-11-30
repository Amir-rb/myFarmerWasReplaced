# do random stuff here
from Movement import *
from Helper import *
from __builtins__ import *


move_to(0,0)

substance = world_size * 2**(num_unlocked(Unlocks.Mazes) - 1)
use_item(Items.Weird_Substance, substance)