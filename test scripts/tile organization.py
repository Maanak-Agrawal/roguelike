# so this is tylers idea

# this is placeholder
class GlobalTile():
  def __init__(self,):
    self.img = 'test so no images or anything'

class TylerChunk():
  def __init__(self, pos: tuple[int, int] | list[int, int], tiles: dict[tuple[int, int]: GlobalTile]):
    self.pos: int = pos
    self.tiles: dict[tuple[int, int]: GlobalTile] = tiles
  
  def render():
    # calculate the positions on screen (this is really really easy to do)
    
    # pretend all of these values are accuratefjehioafjeia
    # these values are in tile positions
    xRange = (0, 34)

    yRange = (0, 12)

    # iterate through these positions and check if they are on screen
      # A) The pos is on screen
          # draw the tile
      # B) Not on screen
          # dont draw
    # THIS IS O(1) for the lookup, and  and O(x + y) for the loop (x is xRange and y is yRange)

class TylerLabyrinth():
  def __init__(self, chunks: dict[int: TylerChunk]):
    self.chunks = chunks

  def render(self,):
    for chunk in self.chunks:
      chunk.render()

# VS

class MaanakLabyrinth():
  def __init__(self, tiles: dict[tuple(int, int): GlobalTile]):
    self.tiles: dict[tuple[int, int]: GlobalTile] = tiles

  def render(self,):
    # calculate the positions on screen (this is really really easy to do)
    
    # pretend all of these values are accurate

    # these values are in tile positions
    xRange = (0, 34)

    yRange = (0, 12)

    # iterate through these positions and check if they are on screen
      # A) The pos is on screen
          # draw the tile
      # B) Not on screen
          # dont draw
    # THIS IS O(1) for the lookup, and  and O(x + y) for the loop (x is xRange and y is yRange)


# I think that the chunk idea is good, but I made this little chart to help see the different pros and cons:
# I did this so i dont have to spam so many comments down :)

pros = '''
1) If we want to have perfectly square edges then chunks are good
2) It might be a little easier to read (all code involving labyrinth)

3) Easier to find everything on screen. We can just go to all chunks on screen and mess with them.

4) Basically, just helps really organize everything better

'''

cons = '''
1) If we plan on creating 1 labyrinth at a time the extra organization isnt as valuable

2) According to my procedural gen idea (see the doc) we might have chunks that contain 1 or 2 tiles.
  That means the whole class is pretty much just a waste of memory

  
3) May add some complexity to the games coordinate system. Usually i have 3 sets of positions. 
   1) Game position. All the logic uses this.
   2) Tile position. Tiles use these mostly. 
   3) Screen position -> Game Pos - offset

   Conversions: Tile Pos -> Game pos = tilePos * tileSize. Game pos -> tile pos = game pos / tileSize. 
   

'''

# What Am i leaning towards? Honestly, the chunks didnt sound necessary, but the more i thought about it the better they seemed.
