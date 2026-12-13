# Beyond the Screen: World Coordinates and a Following Camera

## Read-aloud review: Enemy movement limits

Before we begin the camera demonstration, let's review how the Enemy is kept
between two horizontal positions. In `enemy.py`, these two lines set the
positions using the Enemy's starting x coordinate:

```python
self.left_limit = x - 60
self.right_limit = x + 60
```

The variable `x` is the Enemy image's starting left edge. If the Enemy starts
at x = 200, its left limit is 140 and its right limit is 260. That gives the
Enemy a 120-pixel range, with its starting position in the middle. These
limits refer to the Enemy's left edge, the x value stored in
`self.position.x`.

In `update`, the Enemy first moves horizontally using its direction, speed,
and the time since the previous frame. Then it checks whether its x position
has reached or passed either limit. The `<=` check means at or to the left
of the left limit. When that happens, the code sets the position exactly to
the left limit and sets `self.direction` to `1`. A direction of `1` makes
the next movement go right. The `>=` check means at or to the right of the
right limit. When that happens, the code sets the position exactly to the
right limit and sets the direction to `-1`, so the next movement goes left.

Setting the position exactly to the limit prevents the Enemy from drifting
past the allowed range, even if one update moves it slightly beyond the
limit. The `elif` means the right-limit check is only considered when the
left-limit condition was false. Together, these checks make the Enemy move
back and forth between its two set positions.

## Teaching sequence

- **Minutes 0-5:** Recap how the Player, World, and sprite Group work together.
- **Minutes 5-15:** Introduce world coordinates, screen coordinates, and the camera task.
- **Minutes 15-20:** Give the World its dimensions and separate them from the window size.
- **Minutes 20-30:** Explain camera offsets and how `Surface.blit` places a world image on screen.
- **Minutes 30-35:** Change the World drawing method to accept the camera offset.
- **Minutes 35-45:** Explain following and clamping the camera, and keep Player movement in the World.
- **Minutes 45-50:** Connect the camera to the main loop and check the scrolling result.

This walkthrough builds on the Player movement and World collision work from the previous demonstrations. The level measures 800 by 600 pixels: it has 16 columns and 12 rows, with each tile 50 pixels wide and high. The window currently has the same dimensions, so there is no extra part of the level to reveal by scrolling. In this demonstration, we'll make the window 600 by 400 pixels and keep the dungeon at 800 by 600 pixels. This lets the camera reveal different parts of the existing dungeon as the Player moves.

## Minutes 0-5: Recap the previous walkthrough

Open `player.py`, `world.py`, and `main.py`.

The Player has an image in `self.image` and a rectangle in `self.rect`. The rectangle records the Player's location and is used by the wall checks. `self.position` is a `pygame.Vector2` used while movement is calculated. The World stores the dungeon grid, creates a `pygame.Rect` for each wall tile, and draws the floor and wall tile images. In the previous walkthrough, the Enemy was given movement and wall response using the same World wall rectangles, and the Group was used to update and draw sprites together.

Explain that the next change keeps those responsibilities. Player and Enemy movement and wall collision continue to use locations in the dungeon. The camera changes where the dungeon and sprites appear in the window; it does not move the Player or Enemy through the dungeon or move the wall rectangles. The Group can still update its sprites, while drawing needs an offset-aware loop so every sprite appears in the correct screen location.

## Minutes 5-15: Introduce the camera task

Explain the two coordinate systems using the existing dimensions:

- A **World coordinate** is a location in the whole dungeon. The Player's `self.position`, the Player's collision rectangle, and the wall rectangles use World coordinates. The dungeon begins at `(0, 0)` and extends to `(800, 600)`.
- A **screen coordinate** is a location inside the visible window. The window for this demonstration is 600 pixels wide and 400 pixels high. Its top-left corner is `(0, 0)`.
- A **camera offset** says how far the visible window has moved from the top-left corner of the dungeon. If the camera offset is `(100, 50)`, a World location `(300, 200)` is drawn at screen location `(200, 150)`.

The conversion is:

```python
screen_position = world_position - camera_offset
```

The camera follows the Player by choosing an offset that puts the Player near the middle of the window. Near the edges of the dungeon, the offset is limited so the camera does not show space beyond the level.

Point out the reason the current game cannot scroll yet: `WIDTH` and `HEIGHT` are both the window size and the values used to keep the Player inside the visible area. Also, `World.draw(screen)` draws each tile at its unshifted World location. We will give the World its own dimensions, keep the Player inside those World dimensions, and subtract the camera offset only when drawing.

## Minutes 15-20: Give the World its dimensions

In `world.py`, inside `World.__init__`, add the World dimensions after `self.tile_map` has been assigned. The map has 12 rows and each row has 16 tile IDs; each tile is 50 pixels across and high.

```python
self.width = len(self.tile_map[0]) * self.TILE_SIZE
self.height = len(self.tile_map) * self.TILE_SIZE
```

`len(self.tile_map[0])` counts the columns in the first map row. `len(self.tile_map)` counts the rows. Multiplying by the tile size converts those counts to pixels. With the current map, `self.width` becomes 800 and `self.height` becomes 600.

In `main.py`, the World is already created with `world = World()`. We will use `world.width` and `world.height` for movement limits. The window dimensions will instead describe only the visible portion of the level.

## Minutes 20-30: Explain camera offsets and drawing

`pygame.Vector2` can store the camera's x and y offset together, and its components can hold fractional values. The camera offset is a viewing position, not a new Player position. For example:

```python
camera_offset = pygame.Vector2(100, 50)
```

When the game draws an image, `Surface.blit` takes the image and its destination position. The World currently calls `screen.blit(tile_surface, position)`. To scroll the dungeon, it will subtract the camera offset from each tile's World position before calling `blit`:

```python
screen_position = (world_x - camera_x, world_y - camera_y)
screen.blit(tile_surface, screen_position)
```

The same subtraction is needed for sprites. The Group's `all_sprites.draw(screen)` uses each sprite's actual `rect`, so it has no camera offset argument. For camera-aware drawing, loop through the sprites and give `blit` a shifted copy of each rectangle:

```python
screen_rect = sprite.rect.move(-camera_x, -camera_y)
screen.blit(sprite.image, screen_rect)
```

`Rect.move` returns a new rectangle. It does not change `sprite.rect`, so the Player's World location and wall collision checks remain intact. The Group can still update all its members; only its built-in drawing call is replaced with the offset-aware loop.

## Minutes 30-35: Draw the World through the camera

In `world.py`, change the method header from `def draw(self, screen):` to `def draw(self, screen, camera_offset):`. Inside the nested tile loops, keep the existing tile lookup and World position calculation. Before calling `screen.blit`, subtract the rounded camera coordinates from the tile's x and y values.

The essential drawing calculation is:

```python
camera_x = round(camera_offset.x)
camera_y = round(camera_offset.y)
screen.blit(tile_surface, (world_x - camera_x, world_y - camera_y))
```

Use `world_x` and `world_y` for the tile's location before the camera shift. Rounding makes the destination whole-pixel coordinates expected for this drawing step. Pygame clips the parts of a tile that fall outside the window, so the World does not need to erase or move tiles that are off-screen.

Have the learner update `World.draw` and its call site only after the method accepts `camera_offset`; the main loop will pass the offset in the last implementation step.

## Minutes 35-45: Explain following the Player and preserving World positions

The camera should follow the Player's center. If the window is 600 by 400, its center is `(300, 200)`. Subtracting half the window size from the Player's center gives the offset that would place the Player in the middle:

```python
camera_offset.x = player.rect.centerx - SCREEN_WIDTH / 2
camera_offset.y = player.rect.centery - SCREEN_HEIGHT / 2
```

At the dungeon's left or top edge, these calculations can produce a negative offset. At the right or bottom edge, they can move the view beyond the dungeon. Limit each component to the valid range:

```python
camera_offset.x = max(0, min(world.width - SCREEN_WIDTH, camera_offset.x))
camera_offset.y = max(0, min(world.height - SCREEN_HEIGHT, camera_offset.y))
```

For this map and window, the camera x offset can range from 0 to 200, and the y offset can range from 0 to 200. At the edges, the Player will no longer stay centered because the camera stops at the dungeon boundary. This keeps the view filled with the level.

The Player must be allowed to walk through World coordinates beyond the window's right and bottom edges. In `player.py`, rename the `update` parameters `screen_width` and `screen_height` to `world_width` and `world_height`, then use those names in the final clamp. The Player should be limited by `world_width - self.size` and `world_height - self.size`, not by the window dimensions. The wall rectangles remain in World coordinates, so the existing collision checks continue to work without subtracting the camera offset.

Use this small fragment to show the updated clamp:

```python
self.position.x = max(0, min(world_width - self.size, self.position.x))
self.position.y = max(0, min(world_height - self.size, self.position.y))
```

## Minutes 45-50: Connect the camera and check the result

In `main.py`, make these changes in order:

1. Set the window dimensions to `SCREEN_WIDTH = 600` and `SCREEN_HEIGHT = 400`, then pass them to `pygame.display.set_mode`. These values now describe only the visible window.
2. Keep the World at its map-derived size. After `world = World()`, create `camera_offset = pygame.Vector2(0, 0)`.
3. Change the Group update call to pass `world.width` and `world.height` to sprite updates instead of the window dimensions. Keep passing `world.walls` so Player collision continues to use the World rectangles.
4. After updating the sprites and before drawing, calculate and clamp `camera_offset` using the Player center and the formulas from the previous section.
5. Change `world.draw(screen)` to `world.draw(screen, camera_offset)`.
6. Replace `all_sprites.draw(screen)` with a loop over `all_sprites`. For each sprite, use `sprite.rect.move(-round(camera_offset.x), -round(camera_offset.y))` as the destination for `screen.blit(sprite.image, ...)`.

Run `python main.py`. Move right or down. When the Player reaches the middle of the window, the dungeon should begin moving in the opposite direction while the Player stays near the middle. Near the right or bottom edge of the dungeon, the camera stops and the Player can move toward the edge of the visible window. Check that the Player still stops at wall tiles. If the dungeon scrolls but the Player does not, check that the sprite drawing loop subtracts the camera offset. If the Player stops at the window boundary, check that `player.py` clamps against World dimensions and that `main.py` passes `world.width` and `world.height`.

## Reference implementation

Use these snippets after attempting the changes. They show the required edits while leaving the existing map and collision logic in place.

### `world.py`

After assigning `self.tile_map` in `World.__init__`, calculate the pixel dimensions:

```python
self.width = len(self.tile_map[0]) * self.TILE_SIZE
self.height = len(self.tile_map) * self.TILE_SIZE
```

Replace `World.draw` with:

```python
def draw(self, screen, camera_offset):
    camera_x = round(camera_offset.x)
    camera_y = round(camera_offset.y)

    for row_index, row in enumerate(self.tile_map):
        for column, tile_id in enumerate(row):
            tile_surface = self.tile_images[tile_id]
            world_x = column * self.TILE_SIZE
            world_y = row_index * self.TILE_SIZE

            screen.blit(
                tile_surface,
                (world_x - camera_x, world_y - camera_y)
            )
```

### `player.py`

Change the update method header and its final clamp to use World dimensions:

```python
def update(self, keys, dt, world_width, world_height, walls):
    # Keep the existing direction, movement, and wall collision code here.

    self.position.x = max(0, min(world_width - self.size, self.position.x))
    self.position.y = max(0, min(world_height - self.size, self.position.y))
    self.rect.topleft = (round(self.position.x), round(self.position.y))
```

Do not remove the existing movement or wall collision loops when changing the parameter names and clamp.

### `main.py`

Use distinct names and sizes for the window:

```python
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
```

After `world = World()`, set up the camera:

```python
camera_offset = pygame.Vector2(0, 0)
```

In the game loop, update sprites using World dimensions, calculate the camera after the update, and draw the World and sprites with the offset:

```python
all_sprites.update(keys, dt, world.width, world.height, world.walls)

camera_offset.x = player.rect.centerx - SCREEN_WIDTH / 2
camera_offset.y = player.rect.centery - SCREEN_HEIGHT / 2
camera_offset.x = max(0, min(world.width - SCREEN_WIDTH, camera_offset.x))
camera_offset.y = max(0, min(world.height - SCREEN_HEIGHT, camera_offset.y))

screen.fill(BACKGROUND_COLOR)
world.draw(screen, camera_offset)

camera_x = round(camera_offset.x)
camera_y = round(camera_offset.y)
for sprite in all_sprites:
    screen_rect = sprite.rect.move(-camera_x, -camera_y)
    screen.blit(sprite.image, screen_rect)
```

The Group still updates the sprites. The manual loop is needed for drawing because it shifts each image into screen coordinates while leaving each sprite's World rectangle unchanged.
