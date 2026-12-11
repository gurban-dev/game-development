# Enemy: Review and Back-and-Forth Movement

In Pygame, a sprite is a game object represented by an image and a rectangle
that gives the image's position. The Player and Enemy are sprites, and a
sprite Group can update and draw them.

## Plan

- **Minutes 0-5:** Recap the main ideas from the previous walkthrough.
- **Minutes 5-10:** Review the code already present in `enemy.py`.
- **Minutes 10-35:** Learn the pieces needed to make the Enemy move back and
  forth, then connect it to the existing sprite Group.

The Sprite setup, image loading, scaling, and rectangle creation are already
in `enemy.py`. This walkthrough explains those parts, then introduces small
code fragments for the remaining work. It does not provide the complete
class for copying.

## Minutes 0-5: Recap the previous walkthrough

Open `world.py` and `main.py`.

“The World now describes the dungeon as a two-dimensional list. Each number
is a tile ID, such as floor or wall. The World uses those IDs to choose a
tile Surface and blit it at the cell's screen position. It also builds
`self.walls` from the wall tiles, so the Player can continue checking those
rectangles for collisions.

Inside the `World` class, the list is called `self.walls`. In `main.py`, the
World object is named `world`, so the code correctly accesses that same list
as `world.walls`.

“The Player and Enemy are sprites. Each sprite has an `image` for its
appearance and a `rect` for its drawing position. The sprite Group in
`main.py` updates and draws its members. The Group's update call passes the
same frame information to each member, and its draw call draws each image at
that sprite's rectangle. The World is drawn before the Group, so the sprites
appear on top of the dungeon.”

Point to the existing frame calls in `main.py`:

```python
all_sprites.update(keys, dt, WIDTH, HEIGHT, world.walls)
world.draw(screen)
all_sprites.draw(screen)
```

Explain that the Enemy's `update()` method must accept the values passed by
`all_sprites.update(...)`, even if the Enemy does not use every value.

## Minutes 5-10: Review the code already in `enemy.py`

Open `enemy.py` and read its constructor:

```python
class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size, color, image_path):
        super().__init__()

        loaded_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(loaded_image, (size, size))
        self.rect = self.image.get_rect(topleft=(x, y))
```

These lines are already implemented. Explain what each part does:

- `class Enemy(pygame.sprite.Sprite)` makes Enemy objects usable as members
  of the Pygame sprite Group.
- `super().__init__()` initializes the Sprite base class. Do not add this a
  second time.
- `pygame.image.load(image_path).convert_alpha()` reads the image file and
  prepares its Surface for display while preserving any transparency in the
  source image.
- `pygame.transform.scale(loaded_image, (size, size))` resizes the loaded
  image to the requested width and height and stores it as `self.image`.
- `self.image.get_rect(topleft=(x, y))` creates a rectangle matching the
  resized image and sets its top-left position to `(x, y)`. The Group uses
  `self.image` and `self.rect` when it draws the Enemy.

Review the constructor parameters in
`def __init__(self, x, y, size, color, image_path):`:

- `self` is the Enemy object being initialized. Python supplies it
  automatically when a method is called on an object.
- `x` and `y` are the image's starting screen coordinates, measured from its
  top-left corner.
- `size` is used for both the scaled image's width and height.
- `image_path` identifies the image file to load. In `main.py`, the existing
  `adventurer_path` is a `Path` value that can be passed here.
- `color` would be useful if the class drew its own colored shape. The
  current code loads an image instead, so `color` is unused. Remove it from
  the constructor parameters when finishing this file; keep `image_path`.

At the bottom of `enemy.py`, the current update method is:

```python
def update(self, keys, dt, screen_width, screen_height, walls):
    pass
```

`pass` means this method currently does nothing, so the Enemy stays still.
Next, we will replace `pass` with code that moves the Enemy left and right
between two positions. When it reaches either position, it will turn around
and move toward the other one. It will not chase the Player or handle wall
collision in this exercise.

## Minutes 10-15: Set the Enemy's movement direction and limits

The current Enemy has a rectangle for drawing. A `pygame.Rect` keeps
whole-pixel coordinates. Smooth movement can produce a decimal amount each
frame: for example, at 60 frames per second a speed of 80 pixels per second
moves about 1.33 pixels per frame. If we rounded every 1.33-pixel step
immediately, some of the small movement would be lost. We keep the more
precise x and y values in `self.position` and copy a rounded value into
`self.rect` for drawing.

We use `pygame.Vector2(x, y)` because the Enemy's position has two
coordinates, x and y, and the Vector2 can store decimal values for both. It
is useful when an object's position changes by time-based or directional
steps like this. A Vector2 is not required for every object: for a stationary
object, or one that only moves by whole pixels, a `Rect` alone can be enough.

We also need a speed, a direction, and two x positions where the Enemy
turns around. `x` is the image's left edge. If the Enemy starts at `x = 600`,
the two turn-around positions will be `540` (`600 - 60`) and `660`
(`600 + 60`). When the left edge reaches 540, the Enemy turns right; when it
reaches 660, it turns left. These are chosen movement endpoints, not walls.

We have to add these attributes inside `Enemy.__init__()`, after the
existing `self.rect` assignment:

```python
self.position = pygame.Vector2(x, y)
self.speed = 80
self.direction = 1
self.left_limit = x - 60
self.right_limit = x + 60
```

Explain the roles:

- `self.position` keeps the Enemy's x and y location, including decimal
  amounts so small steps are not rounded away before they accumulate.
- `self.speed` is the movement rate in pixels per second. With a value of 80
  and a frame lasting 1/60 of a second, the Enemy moves about 1.33 pixels
  during that frame before any turn-around adjustment.
- `self.direction` is `1` while moving right and `-1` while moving left.
- `self.left_limit` and `self.right_limit` are the x coordinates of the
  Enemy image's left edge at its two turn-around points. With the example
  start x of 600, they are 540 and 660. The image itself extends to the right
  from each of those positions by its 48-pixel width.

Use a starting position such as `x = 600` and `y = 100`, with a size of 48.
Here, `(600, 100)` is the image's top-left corner. The Enemy's top-left x
position moves between 540 and 660. With a 48-pixel width, its right edge
can reach x = 708, which is still inside the 800-pixel-wide display. Its top
stays at y = 100 and its bottom at y = 148. The wall tiles in the current
map start at y = 150, so this example's 48-pixel-high image stays just above
them while it moves. These coordinates are chosen so the Enemy does not
overlap a wall during this simple movement.

## Minutes 15-25: Understand the update method

The method is named `update()` because the Group calls it once each frame.
A frame is one complete pass through the game loop: the game reads input,
updates its objects, draws the scene, and shows the finished screen. At 60
frames per second, this complete cycle happens about 60 times each second.
Keep the method's five parameters after `self` so it matches the call in
`main.py`:

```python
def update(self, keys, dt, screen_width, screen_height, walls):
```

For this left-and-right movement:

- `self` is the Enemy being moved.
- `dt` is the time since the previous frame. Use it so movement speed does
  not depend on how many frames the computer draws per second.
- `keys` contains the keyboard state, but this Enemy does not respond to
  keyboard input.
- `screen_width` and `screen_height` give the screen dimensions. This Enemy
  does not use them to choose where to turn. It turns at the two x positions
  stored in `self.left_limit` and `self.right_limit` instead.
- `walls` is a list of `pygame.Rect` objects. Each rectangle marks the
  position and size of a solid wall tile. The Player checks whether its own
  rectangle overlaps any of them. This first Enemy does not check its
  rectangle against the wall rectangles. Its example position and movement
  are chosen to stay above the wall tiles, as described earlier.

Explain the movement calculation as three small steps. First, advance the
stored x position by direction times speed times elapsed time:

```python
self.position.x += self.direction * self.speed * dt
```

Next, compare that x position with the left and right limits. At the left
limit, keep the Enemy on the limit and point it right. We assign `1` because
the movement calculation adds `self.speed * dt` when direction is positive,
so the Enemy will move toward larger x coordinates, which is to the right:

```python
if self.position.x <= self.left_limit:
    self.position.x = self.left_limit
    self.direction = 1
```

At the right limit, keep it on the limit and point it left. We assign `-1`
because multiplying the movement by a negative direction makes x decrease,
so the Enemy moves back toward the left. This should be the `elif` case
following the left-limit check:

```python
elif self.position.x >= self.right_limit:
    self.position.x = self.right_limit
    self.direction = -1
```

Finally, copy the rounded x position to the rectangle:

```python
self.rect.x = round(self.position.x)
```

`self.position.x` can contain a decimal value because it accumulates the
Enemy's small movement steps. A `pygame.Rect` uses whole-pixel coordinates.
`round(value)` is Python's built-in function for returning the nearest whole
number when called with one number. For example, `round(4.7)` returns `5`.
Here, `round(self.position.x)` converts the current x position to a whole
number before storing it in `self.rect.x`. In `main.py`, the Group is drawn
with this call:

```python
all_sprites.draw(screen)
```

For each sprite, the Group uses its `image` and `rect`. For the Enemy, that
is conceptually like drawing it with:

```python
screen.blit(enemy.image, enemy.rect)
```

The rectangle supplies the image's drawing position. The Group does not use
`self.position`, which is just the Enemy's movement data. Updating
`self.rect.x` keeps the visible image aligned with that movement position
while preserving the decimal value in `self.position` for the next update.

Add these fragments inside `Enemy.update()` in the order described; do not
replace the whole class with a completed solution.

## Minutes 25-30: Add the Enemy to the existing Group

`main.py` already imports `Enemy` and creates `all_sprites` with the Player.
Find the existing line that creates `all_sprites` with the Player.
Immediately after that line, write a line that creates an Enemy named
`enemy`. Pass these values to its constructor in this order: `x = 600`,
`y = 100`, `size = 48`, and `image_path = adventurer_path`. The existing
variable is spelled `adventurer_path` and contains the image file path. As
we finish the constructor, we will remove `color` from its parameter list.
The Enemy gets its appearance from the loaded image, and the current code
does not use `color` to draw or change that image. After removing the unused
parameter, we do not need to pass a color value when we create the Enemy.

On the next line, write code that adds the `enemy` object to the existing
`all_sprites` Group. Creating the Enemy and adding it to the Group are two
separate steps: the first line makes the object, and the next line registers
it with the Group. No new image file is needed; this example reuses
`adventurer_path`. Its JPEG has no transparency channel. The white background
is stored as ordinary, fully visible image pixels. `convert_alpha()` keeps
transparency when the source image has it; it does not make a JPEG's white
pixels transparent or remove the background.

Once the Enemy is in `all_sprites`, the existing call in `main.py`:

```python
all_sprites.update(keys, dt, WIDTH, HEIGHT, world.walls)
```

makes the Group call `update(keys, dt, WIDTH, HEIGHT, world.walls)` on each
sprite it contains, including the Enemy. These are the frame arguments: the
current keyboard state, elapsed time, screen width and height, and wall
rectangles. The Enemy's `update()` method accepts them, and uses `dt` for its
left-and-right movement.

The existing call `all_sprites.draw(screen)` makes the Group draw every
member's `image` at its `rect` position, including the Enemy's image. We
don't need to add separate `enemy.update()` or `enemy.draw()` calls to the
main loop. The Group already handles both for every member, which is why we
add the Enemy to the Group.

## Minutes 30-35: Check the finished behavior

Run `python main.py` and check that:

- the Player still moves and collides with the dungeon walls;
- the Enemy appears at its starting position;
- the Enemy moves left and right between its limits;
- the image follows the Enemy's rectangle;
- the Group updates and draws both sprites.

If the Enemy moves but its picture does not follow, check that
`self.rect.x` is updated at the end of `Enemy.update()`. If it stays still,
check that the method uses `dt`, updates `self.position.x`, and changes
`self.direction` at both limits.

## Independent project assignment: finish the Enemy

Use the explanations and small examples above as references. Write the code
yourself; this assignment gives the requirements and values but not a
completed solution.

### Your goal

Finish `enemy.py` so the Enemy moves left and right between two chosen x
positions, then add one Enemy to the existing sprite Group in `main.py`.
Keep the Player's movement and wall collision working.

### Suggested work order

1. **Review the constructor.** Remove the unused `color` parameter because
   this Enemy gets its appearance from `image_path`. Keep the existing Sprite
   initialization, image loading, scaling, and rectangle setup unchanged.
2. **Save movement information.** In `Enemy.__init__()`, add a `Vector2`
   position based on the starting x and y, a speed of 80, a direction of 1,
   and two turn-around positions 60 pixels to either side of the starting x.
3. **Complete `Enemy.update()`.** Use the direction, speed, and `dt` to move
   the stored x position. When it reaches the left endpoint, keep it there
   and set direction to 1. When it reaches the right endpoint, keep it there
   and set direction to -1. After checking both endpoints, copy the rounded
   x position into `self.rect.x` so the Group draws the Enemy at its new
   location. Keep the existing update parameters so the Group can call this
   method.
4. **Add the Enemy in `main.py`.** Immediately after the existing
   `all_sprites` Group is created with the Player, create an Enemy using
   x = 600, y = 100, size = 48, and `adventurer_path`. On the next line, add
   that Enemy object to the existing `all_sprites` Group. `main.py` already
   imports `Enemy`, so do not add another import or make a second Group.
5. **Run the game.** Confirm that the Enemy moves between its endpoints, the
   Player still moves and collides with walls, and both images appear through
   the Group calls. The Enemy image uses the existing JPEG, so expect its
   white background to remain visible.

### If you finish early

Make the Enemy's speed and distance between turn-around points constructor
values instead of fixed numbers. Then add a second Enemy at x = 120, y = 500,
with size 32, speed 50, and a 40-pixel distance on each side. Add it to the
same Group and check that both Enemies move independently without touching
the Player or the walls.
