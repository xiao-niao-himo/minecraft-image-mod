# friday, 11/21/25
#purpose: try to add a block into minecraft world
import amulet
from amulet.api.block import Block

# load the level this will automatically find the wrapper that can open the world and set everything up for you.
level = amulet.load_level(r"C:\Users\Owner\AppData\Roaming\.minecraft\saves\ccc-test2")

# read/write the world data here

# pick a game version to work with
gameVersion = ("java", (1, 15, 1))

# getting a block
# get_version_block(x, y, z, dimension type, game version)
block, block_entity = level.get_version_block(0, 70, 0, "minecraft:overworld", gameVersion)

# check if what we're actually "getting" a block from the mc world
# there are some exceptions/errors in calculating this info
if isinstance(block, Block):
    print(block)


# save the changes to the world
level.save()

# close the world
level.close()