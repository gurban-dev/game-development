# Lesson 9: Create an Enemy Sprite

## Goals for today

By the end of this walkthrough:

- created an `Enemy` class in its own module, `enemy.py`;
- made the enemy a `pygame.sprite.Sprite`;
- given it an image and a rectangle so a sprite Group can draw it;
- added an enemy instance to the Group in `main.py`;
- kept the enemy separate from the Player's movement and collision code.

This walkthrough assumes the Lesson 8 changes are in place: `Player` inherits
from `pygame.sprite.Sprite`, and `main.py` uses a Group to update and draw
sprites. If those changes are not in place yet, complete the Lesson 8 project
exercise first.

## What the Enemy class is for

The `Player` class describes the character controlled by the keyboard. An
`Enemy` class will describe a different game object. It can have its own
image, starting location, and behavior. For this first version, the enemy
will stay still. Later, movement or decisions can be added to it.

We will put the class in `enemy.py` because it defines a separate kind of
game object. `main.py` will import the class, create an enemy, and add that
object to the existing sprite Group. `player.py` and `world.py` do not need
changes for this exercise.

## Step 1: Inspect the Player Sprite

Open `player.py` and find:

- the class declaration, which inherits from `pygame.sprite.Sprite`;
- the call to `super().__init__()` in `Player.__init__()`;
- `self.image`, which is the picture the Group draws;
- `self.rect`, which gives the picture's position and is also used for
  collision checks;
- `Player.update()`, which contains behavior specific to the Player.

Inheriting from `pygame.sprite.Sprite` means a Player object can be added to a
Pygame Group, for example with `all_sprites.add(player)`. Once it is in the
Group, `all_sprites.update(...)` calls the Player's `update()` method, and
`all_sprites.draw(screen)` draws the Player's `image` at its `rect` position.
This lets `main.py` update and draw the Player together with other sprites
instead of writing a separate call for each one. Sprite inheritance does not
provide the Player's movement or wall collision; those behaviors remain in
`Player.update()`.

The Enemy also needs an `image` and a `rect` for the Group to draw it. It
does not need the Player's keyboard movement or wall collision. Keep each
class responsible for its own behavior.

## Step 2: Create `enemy.py`

Create a new file named `enemy.py` beside `player.py` and `world.py`. Start
with this outline, then complete each TODO yourself:

```python
import pygame


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size, color):
        # TODO: Initialize the Sprite base class.

        # TODO: Create a Surface of the requested size with transparency.
        # Store it in self.image. No image file is needed for this exercise.

        # TODO: Draw a visible shape on self.image using the color argument.

        # TODO: Create self.rect from self.image and place it at (x, y).

    def update(self, keys, dt, screen_width, screen_height, walls):
        # TODO: Leave the enemy stationary for this first version.
        # The method must accept these arguments because the Group passes
        # the same frame information to every sprite in this project.
        pass
```

### Why create the image in memory?

The Group draws a sprite's `image` Surface at its `rect` position. The
Player's image comes from a file. For this first Enemy, create the Surface
with `pygame.Surface((size, size), pygame.SRCALPHA)` and draw a colored shape
on it with a Pygame drawing function. This gives the Enemy a visible image
without creating or downloading an image file.

Use `self.image.get_rect(topleft=(x, y))` to create a rectangle that matches
the image size and starts at the requested coordinates. The Player uses the
same image-and-rectangle relationship, even though its image comes from a
file.

### Why does `Enemy.update()` accept unused arguments?

In Lesson 8, `main.py` calls the Group's `update()` method with five values:
`keys`, `dt`, `screen_width`, `screen_height`, and `walls`. The Group forwards
those values to each sprite's `update()` method. The Player uses them. This
first Enemy stays still, so its `update()` method does not use any of those
five arguments yet:

- `keys` contains the current keyboard state;
- `dt` is the time elapsed since the previous frame;
- `screen_width` and `screen_height` give the screen dimensions;
- `walls` is the list of wall rectangles.

The Enemy method still needs to accept these arguments because the Group
passes them to every member. Later, Enemy behavior can use whichever values
it needs, such as `dt` for movement or `walls` to avoid obstacles.

The Group does not make the Enemy behave like the Player. It calls an
`update()` method on each object. The Player's method moves the Player; the
Enemy's method is currently empty. Later, the Enemy method can use its own
logic while keeping the same arguments expected by this Group call.

## Step 3: Import and create the Enemy in `main.py`

At the top of `main.py`, add an import beside the other project imports:

```python
from enemy import Enemy
```

Find where `main.py` creates the Player and the sprite Group. Create the
Enemy after the display exists, because its constructor creates a Pygame
Surface. Give it a position that does not overlap the wall or the starting
Player. The wall currently occupies part of the area around `(350, 200)`.

Use the existing `PLAYER_SIZE` constant or choose a smaller size, and choose
a distinct color. Then add the Enemy object to the existing Group. Do not
replace the Group with a second Group; both sprites should be in the same one.

```python
enemy = Enemy(x, y, size, color)
all_sprites.add(enemy)
```

Replace `x`, `y`, `size`, and `color` with values that fit this project.
`Group.add()` adds the object to the existing Group. The existing
`all_sprites.update(...)` call will then reach both the Player and Enemy, and
`all_sprites.draw(screen)` will draw both images. You should not add a
separate `enemy.update(...)` or `enemy.draw(...)` call to the main loop.

## Step 4: Trace the frame

Read the sprite-related lines in `main.py` in order:

1. `Player(...)` creates the Player object.
2. `Enemy(...)` creates the Enemy object.
3. `all_sprites.add(enemy)` puts the Enemy in the same Group as the Player.
4. `all_sprites.update(...)` calls `Player.update(...)` and
   `Enemy.update(...)`.
5. `all_sprites.draw(screen)` draws each object's `image` at its `rect`.

For these two objects, the update call is conceptually equivalent to:

```python
player.update(keys, dt, WIDTH, HEIGHT, world.walls)
enemy.update(keys, dt, WIDTH, HEIGHT, world.walls)
```

The Group performs that repeated call for you. The two methods do not have to
do the same thing: the Player moves from keyboard input, while this first
Enemy remains still.

## Step 5: Check your work

Run the game and check that:

- the Player still moves and collides with the wall as before;
- the Enemy's colored shape appears at the location you chose;
- the Enemy appears in front of the background because the Group is drawn
  after the background and World;
- no extra image file was needed;
- `main.py` uses the Group to update and draw both objects.

If the Enemy does not appear, check that the class sets both `self.image`
and `self.rect`, that `all_sprites.add(enemy)` runs after the Group is
created, and that `Enemy` inherits from `pygame.sprite.Sprite`.

## Next step

After the stationary Enemy works, add a small behavior to `Enemy.update()`.
For example, make it move back and forth between two x coordinates. Keep that
behavior inside `enemy.py`; do not put Enemy-specific movement in `main.py`.

## Plan: build a dungeon from a tile grid

This section covers the Lesson 9 syllabus topic: two-dimensional lists,
tile IDs, and data-driven maps. The goal is to replace the hand-placed wall
rectangle in `world.py` with a small tile map, while keeping the same
`world.draw(screen)` and `world.walls` interface used by `main.py` and
`Player.update()`.

### 25-minute demonstration

#### Minutes 0-5: Why represent the level as a grid?

Open `world.py` and show the existing wall list inside `World.__init__()`:

```python
        self.walls = [
            pygame.Rect(350, 200, 150, 200)
        ]
```

Explain:

Right now, the World stores one wall as a rectangle with a position, width,
and height. That works for one wall, but a dungeon made from many floor and
wall pieces would take many separate rectangles to describe. A grid gives us
a simpler map: each position in the grid represents one tile in the level.

Our grid will be a two-dimensional list. The outer list contains rows, and
each row is another list containing the tiles from left to right. We will
read it as `tile_map[row][column]`: the row chooses the y position, and the
column chooses the x position.

Show a small example. This is only an illustration; the project map will
have 12 rows and 16 columns so it fills the 800-by-600 display with
50-pixel tiles:

```python
tile_map = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]
```

Each number is a tile ID, which is a label for a type of tile. In this map,
zero means floor and one means wall. The numbers describe the level layout;
they are not colors and they are not images. That separation is useful: we
can change the map by changing IDs without rewriting the drawing code.

#### Minutes 5-10: Connect tile IDs to the project

Point to the wall list shown above. Tell the learner that you are going to
replace that block inside `World.__init__()` with the tile map, tile
Surfaces, and wall rectangles generated from the map. The `self.walls` name
will remain because `Player.update()` already receives `world.walls`.

First, add these three class attributes directly under `class World:` and
above `def __init__(self):`:

```python
    TILE_SIZE = 50
    FLOOR = 0
    WALL = 1
```

Then, inside `World.__init__()`, remove the existing `self.walls = [...]`
block shown above and put this grid in its place:

```python
        self.tile_map = [
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
            [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        ]
```

Each row has 16 IDs, and the list has 12 rows. `0` is floor and `1` is
wall. The outer rows and columns are walls. The interior wall pattern is
inside rows 3 through 7, leaving the Player's starting tile at row 2,
column 2 clear.

Now explain:

The World is still the right place for level data. We replaced one large,
manually placed rectangle with many tile IDs. Next we will recreate
`self.walls` by scanning this map and making one collision rectangle for each
wall tile. The Player still checks `world.walls`; we do not need to change
the Player's collision logic.

Explain the coordinate conversion:

A tile's screen x coordinate is its column multiplied by the tile size. Its
screen y coordinate is its row multiplied by the tile size. For example, if
tiles are 50 pixels wide, column 3 starts at x equals 150. Row 2 starts at y
equals 100. We use the same calculation both to draw a tile and to make its
collision rectangle.

Show the coordinate expression that will be used both when drawing tiles
and when making wall rectangles:

```python
x = column * self.TILE_SIZE
y = row_index * self.TILE_SIZE
```

#### Minutes 10-16: Create tile Surfaces without image files

Return to `World.__init__()`. Immediately after the `self.tile_map` block,
add code to create the two tile Surfaces and store them in
`self.tile_images`. Explain that these lines replace the need for image
files in this exercise:

A `pygame.Surface` is a rectangular area that can hold colors and be drawn
onto. For this first map, we can create floor and wall tile Surfaces in
memory, so we do not need image files. `.fill()` colors the whole tile with
its base color. Then `pygame.draw.rect()` can draw a narrow outline along the
tile's edges in a second color. In the example below, the `3` means the
outline is three pixels thick; the middle of the tile keeps its base color.

We create these tile Surfaces once in `World.__init__()`, then reuse them
for every matching tile. The grid stores IDs, and a dictionary such as
`self.tile_images` maps each ID to the Surface that represents it.

Show the complete tile-Surface setup to add at that location:

```python
        floor_surface = pygame.Surface((self.TILE_SIZE, self.TILE_SIZE))
        floor_surface.fill((35, 40, 55))
        pygame.draw.rect(
            floor_surface,
            (48, 55, 72),
            floor_surface.get_rect(),
            1,
        )

        wall_surface = pygame.Surface((self.TILE_SIZE, self.TILE_SIZE))
        wall_surface.fill((90, 95, 120))
        pygame.draw.rect(
            wall_surface,
            (145, 150, 175),
            wall_surface.get_rect(),
            3,
        )

        self.tile_images = {
            self.FLOOR: floor_surface,
            self.WALL: wall_surface,
        }
```

Immediately after this setup, add the code that rebuilds `self.walls` from
the wall IDs. This replaces the old hand-written `pygame.Rect(350, 200,
150, 200)` entry:

```python
        self.walls = []
        for row_index, row in enumerate(self.tile_map):
            for column, tile_id in enumerate(row):
                if tile_id == self.WALL:
                    x = column * self.TILE_SIZE
                    y = row_index * self.TILE_SIZE
                    self.walls.append(
                        pygame.Rect(x, y, self.TILE_SIZE, self.TILE_SIZE)
                    )
```

This keeps the same `self.walls` list that the Player already expects, but
now every wall tile contributes its own collision rectangle.

#### Minutes 16-21: Draw the map with blit

In `World.draw()`, remove this existing loop (the indentation below shows it
inside the method):

```python
        for wall in self.walls:
            pygame.draw.rect(
                screen,
                (110, 110, 130),
                wall
            )
```

Replace that entire loop with this nested loop at the same indentation level:

To render the map, `World.draw()` visits every row and every tile in that
row. It looks up the tile ID in `self.tile_images`, calculates the tile's
pixel position, and calls `screen.blit()` to place the tile Surface there.
That is the connection between the map data and what we see on screen.

```python
        for row_index, row in enumerate(self.tile_map):
            for column, tile_id in enumerate(row):
                tile_surface = self.tile_images[tile_id]
                position = (
                    column * self.TILE_SIZE,
                    row_index * self.TILE_SIZE,
                )
                screen.blit(tile_surface, position)
```

`enumerate()` gives us both the location in the list and the value stored
there. The row index and column become pixel coordinates after we multiply
them by the tile size. We draw the World before the sprites in `main.py`, so
the Player and Enemy remain visible on top of the floor and walls.

#### Minutes 21–25: Review where each change went

Summarize the edits by pointing to their locations:

- The `TILE_SIZE`, `FLOOR`, and `WALL` values were added directly inside the
  `World` class, above `__init__()`.
- In `World.__init__()`, the old single-rectangle `self.walls` list was
  replaced by `self.tile_map`. Tile Surfaces and `self.tile_images` were
  added below the map. A new loop then builds `self.walls` from wall IDs.
- In `World.draw()`, the old loop that drew gray wall rectangles was replaced
  by a grid loop that blits the matching tile Surface at each cell's pixel
  position.
- `main.py` and `player.py` were not changed. `main.py` still calls
  `world.draw(screen)`, and `Player.update()` still receives `world.walls`.

The two code snippets below are the exact existing calls that continue to
work after the `world.py` change:

```python
world.draw(screen)
player.update(keys, dt, WIDTH, HEIGHT, world.walls)
```

### 15-minute project implementation

Make the implementation in `world.py`. Keep the public interface used by the
rest of the project: `World.draw(screen)` draws the level and `self.walls`
contains collision rectangles.

#### Minutes 0-3: Define the tile data

1. Add a tile size and named IDs for floor and wall in `World`.
2. Replace the hard-coded wall list with a two-dimensional list of tile IDs.
3. Make the map dimensions fit the 800 by 600 display. For a 50-pixel tile,
   use 12 rows and 16 columns.
4. Keep the Player's starting tile clear and place a few wall IDs to create
   an interior obstacle.

#### Minutes 3-7: Make the tile Surfaces

1. Create one `pygame.Surface` for the floor and one for the wall, each the
   size of a tile.
2. Use `.fill()` to give them different base colors.
3. Use `pygame.draw.rect()` on at least one tile Surface to add a visible
   border or detail.
4. Store the IDs and Surfaces in a dictionary such as `self.tile_images`.
   Do not load or create image files.

#### Minutes 7-11: Derive walls and draw the grid

1. Build `self.walls` by scanning the map. For each wall ID, create a
   `pygame.Rect` at `(column * tile_size, row * tile_size)` with one tile's
   width and height.
2. Rewrite `World.draw(screen)` to visit each grid cell, select its Surface
   by tile ID, calculate its pixel position, and blit it onto the screen.
3. Do not change how `main.py` calls `world.draw(screen)` or how the Player
   receives `world.walls`.

#### Minutes 11-15: Run and inspect

Run `python main.py` and check that:

- floor and wall tiles fill the intended map area;
- each wall tile lines up with a collision rectangle;
- the Player can still move through floor tiles and is blocked by wall tiles;
- the Player and Enemy are drawn over the map;
- the new level layout can be changed by editing tile IDs in the grid.

If a wall is drawn in the wrong cell, compare the row and column used by the
drawing loop with the row and column used to create `self.walls`. Both must
use the same tile size and coordinate calculation.
