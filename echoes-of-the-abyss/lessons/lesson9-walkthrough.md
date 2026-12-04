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

In Lesson 8, `main.py` calls the Group's `update()` method with the keyboard
state, elapsed time, screen dimensions, and wall rectangles. The Group
forwards those values to each sprite's `update()` method. The Player uses
them. This first Enemy stays still, so it does not need the values yet, but
its method must accept them when it belongs to the same Group.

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

#### Minutes 0–5: Why represent the level as a grid?

Open `world.py` and point to the current `self.walls` list. Explain:

“Right now, the World stores one wall as a rectangle with a position, width,
and height. That works for one wall, but a dungeon made from many floor and
wall pieces would take many separate rectangles to describe. A grid gives us
a simpler map: each position in the grid represents one tile in the level.”

“Our grid will be a two-dimensional list. The outer list contains rows, and
each row is another list containing the tiles from left to right. We will
read it as `tile_map[row][column]`: the row chooses the y position, and the
column chooses the x position.”

Show a small example:

```python
tile_map = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1],
    [1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1],
]
```

“Each number is a tile ID, which is a label for a type of tile. In this map,
zero means floor and one means wall. The numbers describe the level layout;
they are not colors and they are not images. That separation is useful: we
can change the map by changing IDs without rewriting the drawing code.”

#### Minutes 5–10: Connect tile IDs to the project

Point to `World.__init__()` and explain:

“The World is still the right place for level data. We will replace its one
manually placed rectangle with the tile grid. We will also keep a
`self.walls` list, but build its rectangles from the wall IDs in the grid.
The Player already checks `world.walls` for collisions, so preserving that
list lets the map change without rewriting the Player's collision logic.”

Explain the coordinate conversion:

“A tile's screen x coordinate is its column multiplied by the tile size. Its
screen y coordinate is its row multiplied by the tile size. For example, if
tiles are 50 pixels wide, column 3 starts at x equals 150. Row 2 starts at y
equals 100. We use the same calculation both to draw a tile and to make its
collision rectangle.”

Show the key expression:

```python
x = column * self.tile_size
y = row_index * self.tile_size
```

#### Minutes 10–16: Create tile Surfaces without image files

Explain:

“A `pygame.Surface` is a rectangular area that can hold colors and be drawn
onto. For this first map, we can create floor and wall tile Surfaces in
memory, so we do not need image files. We fill each Surface with a base
color. We can use `pygame.draw.rect()` on the wall Surface to add a border or
detail.”

“We create these tile Surfaces once in `World.__init__()`, then reuse them
for every matching tile. The grid stores IDs, and a dictionary such as
`self.tile_images` maps each ID to the Surface that represents it.”

Illustrate the mapping idea:

```python
self.tile_images = {
    self.FLOOR: floor_surface,
    self.WALL: wall_surface,
}
```

#### Minutes 16–21: Draw the map with blit

Explain:

“To render the map, `World.draw()` visits every row and every tile in that
row. It looks up the tile ID in `self.tile_images`, calculates the tile's
pixel position, and calls `screen.blit()` to place the tile Surface there.
That is the connection between the map data and what we see on screen.”

Show the drawing pattern:

```python
for row_index, row in enumerate(self.tile_map):
    for column, tile_id in enumerate(row):
        tile_surface = self.tile_images[tile_id]
        position = (
            column * self.tile_size,
            row_index * self.tile_size,
        )
        screen.blit(tile_surface, position)
```

“`enumerate()` gives us both the location in the list and the value stored
there. The row index and column become pixel coordinates after we multiply
them by the tile size. We draw the World before the sprites in `main.py`, so
the Player and Enemy remain visible on top of the floor and walls.”

#### Minutes 21–25: Review the change before implementation

Summarize:

“We will make the map data and tile drawing changes in `world.py`. We will
keep `World.draw(screen)` as the method that paints the level. We will keep
`world.walls` as a list of `pygame.Rect` objects, built from the wall tiles,
so `Player.update()` can continue checking collisions. `main.py` should not
need to know the grid's details; it still asks the World to draw and passes
the World’s walls to the Player.”

### 15-minute project implementation

Make the implementation in `world.py`. Keep the public interface used by the
rest of the project: `World.draw(screen)` draws the level and `self.walls`
contains collision rectangles.

#### Minutes 0–3: Define the tile data

1. Add a tile size and named IDs for floor and wall in `World`.
2. Replace the hard-coded wall list with a two-dimensional list of tile IDs.
3. Make the map dimensions fit the 800 by 600 display. For a 50-pixel tile,
   use 12 rows and 16 columns.
4. Keep the Player's starting tile clear and place a few wall IDs to create
   an interior obstacle.

#### Minutes 3–7: Make the tile Surfaces

1. Create one `pygame.Surface` for the floor and one for the wall, each the
   size of a tile.
2. Use `.fill()` to give them different base colors.
3. Use `pygame.draw.rect()` on at least one tile Surface to add a visible
   border or detail.
4. Store the IDs and Surfaces in a dictionary such as `self.tile_images`.
   Do not load or create image files.

#### Minutes 7–11: Derive walls and draw the grid

1. Build `self.walls` by scanning the map. For each wall ID, create a
   `pygame.Rect` at `(column * tile_size, row * tile_size)` with one tile's
   width and height.
2. Rewrite `World.draw(screen)` to visit each grid cell, select its Surface
   by tile ID, calculate its pixel position, and blit it onto the screen.
3. Do not change how `main.py` calls `world.draw(screen)` or how the Player
   receives `world.walls`.

#### Minutes 11–15: Run and inspect

Run `python main.py` and check that:

- floor and wall tiles fill the intended map area;
- each wall tile lines up with a collision rectangle;
- the Player can still move through floor tiles and is blocked by wall tiles;
- the Player and Enemy are drawn over the map;
- the new level layout can be changed by editing tile IDs in the grid.

If a wall is drawn in the wrong cell, compare the row and column used by the
drawing loop with the row and column used to create `self.walls`. Both must
use the same tile size and coordinate calculation.
