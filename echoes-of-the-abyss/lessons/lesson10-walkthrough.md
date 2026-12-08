# Enemy Sprite: Review and Patrol Behavior

## Plan

- **Minutes 0–5:** Recap the main ideas from the previous walkthrough.
- **Minutes 5–10:** Review the code already present in `enemy.py`.
- **Minutes 10–35:** Learn the pieces needed to finish the Enemy's patrol
  behavior and connect it to the existing sprite Group.

The Sprite setup, image loading, scaling, and rectangle creation are already
in `enemy.py`. This walkthrough explains those parts, then introduces small
code fragments for the remaining work. It does not provide the complete
class for copying.

## Minutes 0–5: Recap the previous walkthrough

Open `world.py` and `main.py`.

“The World now describes the dungeon as a two-dimensional list. Each number
is a tile ID, such as floor or wall. The World uses those IDs to choose a
tile Surface and blit it at the cell's screen position. It also builds
`world.walls` from the wall tiles, so the Player can continue checking those
rectangles for collisions.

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

## Minutes 5–10: Review the code already in `enemy.py`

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
The next part replaces that placeholder with a simple horizontal patrol.

## Minutes 10–15: Add movement information to the Enemy

The current Enemy has a rectangle for drawing, but movement needs a few more
values: a position that can keep fractions between frames, a speed, a
direction, and two horizontal limits. Add these attributes inside
`Enemy.__init__()`, after the existing `self.rect` assignment:

```python
self.position = pygame.Vector2(x, y)
self.speed = 80
self.direction = 1
self.left_limit = x - 60
self.right_limit = x + 60
```

Explain the roles:

- `self.position` keeps the Enemy's movement location between whole pixels.
- `self.speed` is how many pixels it moves per second.
- `self.direction` is `1` while moving right and `-1` while moving left.
- `self.left_limit` and `self.right_limit` are the x positions where the
  Enemy reverses direction. They describe the Enemy's left edge.

Use a starting position such as `x = 600` and `y = 100`, with a size of 48.
Those values keep the patrol in an open part of the current map and within
the 800-pixel-wide display.

## Minutes 15–25: Understand the update method

The method is named `update()` because the Group calls it once each frame.
Keep its five parameters after `self` so it matches the call in `main.py`:

```python
def update(self, keys, dt, screen_width, screen_height, walls):
```

For the horizontal patrol:

- `self` is the Enemy being moved.
- `dt` is the time since the previous frame. Use it so movement speed does
  not depend on how many frames the computer draws per second.
- `keys` contains the keyboard state, but this Enemy does not respond to
  keyboard input.
- `screen_width` and `screen_height` give the screen dimensions, but this
  patrol uses fixed limits instead.
- `walls` contains the collision rectangles, but this first patrol will not
  check or collide with walls. Its path is chosen to stay in an open area.

Explain the movement calculation as three small steps. First, advance the
stored x position by direction times speed times elapsed time:

```python
self.position.x += self.direction * self.speed * dt
```

Next, compare that x position with the left and right limits. At the left
limit, keep the Enemy on the limit and point it right:

```python
if self.position.x <= self.left_limit:
    self.position.x = self.left_limit
    self.direction = 1
```

At the right limit, keep it on the limit and point it left. This should be
the `elif` case following the left-limit check:

```python
elif self.position.x >= self.right_limit:
    self.position.x = self.right_limit
    self.direction = -1
```

Finally, copy the rounded x position to the rectangle:

```python
self.rect.x = round(self.position.x)
```

The Group draws from `self.rect`, not from `self.position`, so this last
assignment keeps the visible image aligned with the Enemy's updated
location. Add these fragments inside `Enemy.update()` in the order
described; do not replace the whole class with a completed solution.

## Minutes 25–30: Add the Enemy to the existing Group

`main.py` already imports `Enemy` and creates `all_sprites` with the Player.
After the existing Group creation line, create the Enemy and add it to the
same Group:

```python
all_sprites = pygame.sprite.Group(player)
```

Add these lines immediately after it:

```python
enemy = Enemy(600, 100, 48, adventurer_path)
all_sprites.add(enemy)
```

The constructor call passes `x`, `y`, `size`, and `image_path`, in that
order. Do not pass `color` after removing it from the constructor. No new
image file is needed; this example reuses `adventurer_path`. The JPEG has a
white background, which will remain visible.

Because the Enemy is in `all_sprites`, the existing Group update call passes
it the frame arguments and the existing Group draw call draws it. Do not add
separate `enemy.update()` or `enemy.draw()` calls to the main loop.

## Minutes 30–35: Check the finished behavior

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
