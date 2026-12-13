# Collision Without Cheating: Enemy Movement and Player Wall Sliding

## Read-aloud review: Enemy movement and wall collision

Before we begin, let us review how the Enemy tries to move and responds when
a wall is in its way. Here is the code in `Enemy.update()`:

```python
previous_x = self.position.x
self.position.x += self.direction * self.speed * dt
self.rect.x = round(self.position.x)

for wall in walls:
    if self.rect.colliderect(wall):
        self.position.x = previous_x
        self.rect.x = round(self.position.x)
        self.direction *= -1
        break
```

First, `previous_x` remembers the Enemy's x position before this movement
attempt. The next line adds this frame's movement to that position.
`self.direction` tells whether the Enemy is moving left or right, `self.speed`
sets its movement rate, and `dt` is the time in seconds since the previous
frame. Multiplying by `dt` makes the distance depend on elapsed time.

The Enemy keeps its movement position in `self.position`, which can store
fractional values. Its `self.rect` is the whole-pixel rectangle used for
drawing and collision checks, so `round(self.position.x)` copies the updated
x location into the rectangle as an integer.

The `for` loop checks each rectangle in `walls`, the wall rectangles made by
the World. `self.rect.colliderect(wall)` is true if the Enemy's proposed
rectangle overlaps that wall. If it does, the code restores the saved x
position and updates the rectangle to match. Then `self.direction *= -1`
changes rightward movement to leftward, or leftward movement to rightward.
`break` ends the wall loop because the Enemy has already found a wall and
handled the collision for this update.

In Pygame, a sprite is a game object represented by an image and a rectangle
that gives the image's position. The Player and Enemy are sprites, and a
sprite Group can update and draw them.

## Teaching sequence

- **Minutes 0-5:** Recap the previous walkthrough.
- **Minutes 5-15:** Introduce the Enemy task and review the existing code.
- **Minutes 15-20:** Update the Enemy setup and add it to the Group.
- **Minutes 20-30:** Explain time-based movement and turn-around positions.
- **Minutes 30-35:** Write the Enemy's basic left-and-right movement.
- **Minutes 35-45:** Explain how the Enemy can detect and respond to walls.
- **Minutes 45-50:** Add wall response and check the finished behavior.
- **Minutes 50-60:** Review how the Player resolves movement one axis at a time and why that allows wall sliding.
- **Minutes 60-70:** Refactor the Player's collision code into a helper and verify that it prevents penetration while allowing sliding.

The Sprite setup, image loading, scaling, and rectangle creation already
exist in `enemy.py`. This plan builds on that code. Each explanation gives
the concepts needed for the next short implementation period.

## Minutes 0-5: Recap the previous walkthrough

Open `world.py` and `main.py`.

The World describes the dungeon as a two-dimensional list. Each number is a
tile ID, meaning a label that tells the game which tile type belongs in a
grid cell. For example, `0` means floor and `1` means wall. The World uses
these numbers to choose the matching tile Surface and draw it in the correct
grid position. It also makes wall rectangles from the wall tiles so game
objects can check whether they overlap a wall.

Inside `World`, the wall list is named `self.walls`. In `main.py`, the World
object is named `world`, so the game loop accesses that same list as
`world.walls`. The Group update call passes it to every sprite's update
method:

```python
all_sprites.update(keys, dt, WIDTH, HEIGHT, world.walls)
```

The Group draw call is `all_sprites.draw(screen)`. It draws each sprite's
`image` at its `rect` position. The World is drawn before the Group, so the
Player and Enemy appear on top of the dungeon.

## Minutes 5-15: Introduce the Enemy task and review its current code

Explain the goal for this session:

The Enemy already loads and displays an image. Today we will give it a simple
behavior: it moves left and right, turns around when it reaches a chosen x
position, and turns around if a wall blocks it. It will not chase the Player.
The Player's movement and collision behavior will stay in `player.py`. Later,
we will use its collision approach to make the Player's movement code easier
to read and reuse.

Open `enemy.py` and review the existing constructor:

```python
class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size, color, image_path):
        super().__init__()

        loaded_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(loaded_image, (size, size))
        self.rect = self.image.get_rect(topleft=(x, y))
```

Explain the code that is already there:

- Inheriting from `pygame.sprite.Sprite` lets an Enemy object join a Pygame
  Group. `super().__init__()` initializes the Sprite base class.
- `pygame.image.load(image_path).convert_alpha()` loads the image and
  prepares it for display while preserving transparency already present in
  the source image.
- `pygame.transform.scale(...)` resizes the loaded image to `size` by
  `size` and stores the result as `self.image`.
- `self.image.get_rect(topleft=(x, y))` creates a rectangle matching the
  resized image and places its top-left corner at `(x, y)`. The Group uses
  the image and rectangle to draw the Enemy.

Review the constructor parameters in `__init__(self, x, y, size, color,
image_path)`. `self` is the Enemy object being set up; Python supplies it
automatically. `x` and `y` are the starting screen coordinates of the image's
top-left corner. `size` sets the image width and height. `image_path`
identifies the image file to load. `color` is currently unused because the
Enemy's appearance comes from the loaded image. We will remove `color` from
the constructor parameter list.

At the bottom of `enemy.py`, `update()` currently has a `pass` body. That
means it does nothing, so the Enemy stays still. The Group already calls
`update()` each time through the game loop; we will put the Enemy's movement
and wall response in that method.

## Minutes 15-20: Add movement state and put the Enemy in the Group

Ask for these small changes:

1. Remove the unused `color` parameter from `Enemy.__init__()`. Keep
   `image_path`; the image file provides the Enemy's appearance.
2. After the existing `self.rect` assignment in `Enemy.__init__()`, add a
   movement position using `pygame.Vector2(x, y)`, a speed of `80`, a
   direction of `1`, and two turn-around x positions 60 pixels to either
   side of the starting x.
3. In `main.py`, immediately after the existing Group is created with the
   Player, create an Enemy with x = 200, y = 200, size = 48, and
   `adventurer_path`. Add that object to the same `all_sprites` Group.

The start position is chosen to make the wall response visible. The Enemy's
image begins at x = 200 and is 48 pixels wide, so its right edge begins at
x = 248. A wall tile begins at x = 300 on the same horizontal row. As the
Enemy moves right, it will reach that wall. The map has open floor to its
left, where it can turn around and move again.

The Enemy uses the existing JPEG at `adventurer_path`, so no new image is
needed. Its white background remains visible because JPEG stores no
per-pixel transparency; `convert_alpha()` preserves source transparency but
does not remove a white background.

## Minutes 20-30: Explain time-based movement and turn-around positions

The Group calls `Enemy.update()` once each frame. A frame is one complete
game-loop cycle: the game reads input, updates objects, draws the scene, and
shows the new screen. At 60 frames per second, this cycle happens about 60
times each second.

Keep the update method's parameters in the same order as the Group call:

```python
def update(self, keys, dt, screen_width, screen_height, walls):
```

Explain each parameter:

| Parameter | What it contains | Use for this Enemy |
| --- | --- | --- |
| `self` | The particular Enemy object being updated. Python supplies it automatically. | Read and update this Enemy's position, direction, and rectangle. |
| `keys` | The current keyboard state from `pygame.key.get_pressed()`. | Unused because this Enemy does not respond to keyboard input. |
| `dt` | Time in seconds since the previous frame. | Used to move at a consistent speed across frame rates. |
| `screen_width` | Screen width in pixels, passed as `WIDTH`. | Unused; the Enemy turns at its own chosen x positions. |
| `screen_height` | Screen height in pixels, passed as `HEIGHT`. | Unused; this Enemy does not move vertically. |
| `walls` | The `world.walls` list of wall `pygame.Rect` objects. | Used to check whether the Enemy overlaps a wall. |

In the movement expression, direction is multiplied by speed and elapsed
time. A positive direction moves toward larger x values, to the right. A
negative direction moves toward smaller x values, to the left. Multiplying
by `dt` makes the distance depend on time, not on the number of update calls.

The Enemy keeps its movement location in `self.position`, a `pygame.Vector2`.
That position can hold decimal amounts such as 0.8 pixels. The `pygame.Rect`
uses whole-pixel coordinates for drawing and collision. Keep the decimal
movement in `self.position`, then round its x value when copying it into
`self.rect.x`.

The turn-around positions are the x coordinates of the Enemy image's left
edge. With a start x of 200 and a distance of 60, the left turn-around
position is 140 and the right one is 260. At the left position, set the
direction to `1` so the next movement goes right. At the right position, set
the direction to `-1` so the next movement goes left. Clamp the position to
the endpoint when it reaches or passes it, so it does not drift beyond the
chosen range.

Show the movement expression as a fragment, not as a complete method:

```python
self.position.x += self.direction * self.speed * dt
```

Then ask for the two endpoint checks and the final update to `self.rect.x`.

## Minutes 30-35: Write the basic movement

Have the learner replace the `pass` line in `Enemy.update()` with the basic
movement behavior:

- Move `self.position.x` by direction times speed times `dt`.
- If the x position reaches or passes the left endpoint, clamp it there and
  set direction to `1`.
- Otherwise, if it reaches or passes the right endpoint, clamp it there and
  set direction to `-1`.
- Copy the rounded x position to `self.rect.x`.

At this intermediate point, the Enemy may move into the wall. That is
expected for this step. The next explanation adds the wall check before the
movement is considered complete.

## Minutes 35-45: Explain wall checking and reversing at a wall

The `walls` parameter is a list of rectangles created from wall tiles in
`world.py`. Each rectangle marks the location and size of one solid tile.
The Player uses `self.rect.colliderect(wall)` to find out whether its own
rectangle overlaps a wall rectangle. We will use the same check for the
Enemy.

Explain the order of the wall response:

1. Save the Enemy's x position before attempting to move. This is the
   previous safe position.
2. Apply this frame's horizontal movement and update `self.rect.x` so the
   rectangle represents the proposed new position.
3. Check the proposed rectangle against each rectangle in `walls` using
   `self.rect.colliderect(wall)`.
4. If they overlap, restore the saved x position and restore `self.rect.x`.
   Then reverse direction by multiplying `self.direction` by `-1`.
5. Continue to check the two turn-around positions and sync the rectangle
   after any adjustment.

The overlap check returns `True` when the two rectangles share any area. We
restore the previous x position so the Enemy does not remain inside the wall.
Reversing direction makes it move away from the wall during the next frame.

Show only the core collision response:

```python
if self.rect.colliderect(wall):
    self.position.x = previous_x
    self.rect.x = round(self.position.x)
    self.direction *= -1
    break
```

Explain that `previous_x` must be saved before movement. If it is saved after
the attempted movement, it will not be a safe position to restore. The
`break` stops checking more walls after the Enemy has already found an
overlap and reversed.

## Minutes 45-50: Add the wall response and check the result

Have the learner add the wall-response steps to `Enemy.update()`:

1. Before changing the position, save the current x value in `previous_x`.
2. After moving and updating `self.rect.x`, loop through the `walls`
   parameter.
3. For each wall, check for overlap with `self.rect.colliderect(wall)`.
4. When overlap occurs, restore the saved x value, sync the rectangle, flip
   the direction, and stop checking the remaining walls for this frame.
5. Keep the endpoint checks and final rectangle sync so the Enemy also stays
   within its chosen x range.

Run `python main.py` and check that the Enemy moves toward the wall, stops
before entering it, turns around, and can move back toward its left endpoint.
Also check that the Player still moves and collides with the dungeon walls,
and that both objects are drawn through the existing Group calls.

## Complete project source after the walkthrough

The following are the complete contents of the project files changed in this
walkthrough. `world.py` does not need to change; it already creates the wall
rectangles used by both sprites. The Player code includes the axis-resolution
helper so the Player can stop at a wall while continuing to move along it.

### `enemy.py`

```python
import pygame


class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, size, image_path):
        super().__init__()

        loaded_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(loaded_image, (size, size))
        self.rect = self.image.get_rect(topleft=(x, y))

        self.position = pygame.Vector2(x, y)
        self.speed = 80
        self.direction = 1
        self.left_limit = x - 60
        self.right_limit = x + 60

    def update(self, keys, dt, screen_width, screen_height, walls):
        previous_x = self.position.x
        self.position.x += self.direction * self.speed * dt
        self.rect.x = round(self.position.x)

        for wall in walls:
            if self.rect.colliderect(wall):
                self.position.x = previous_x
                self.rect.x = round(self.position.x)
                self.direction *= -1
                break

        if self.position.x <= self.left_limit:
            self.position.x = self.left_limit
            self.direction = 1
        elif self.position.x >= self.right_limit:
            self.position.x = self.right_limit
            self.direction = -1

        self.rect.x = round(self.position.x)
```

### `player.py`

```python
import pygame


class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, size, speed, image_path):
        super().__init__()

        self.position = pygame.Vector2(x, y)
        self.size = size
        self.speed = speed

        loaded_image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(loaded_image, (size, size))
        self.rect = self.image.get_rect(topleft=(x, y))

    def update(self, keys, dt, screen_width, screen_height, walls):
        direction = pygame.Vector2(0, 0)

        if keys[pygame.K_RIGHT]:
            direction.x += 1

        if keys[pygame.K_LEFT]:
            direction.x -= 1

        if keys[pygame.K_DOWN]:
            direction.y += 1

        if keys[pygame.K_UP]:
            direction.y -= 1

        if direction.length() > 0:
            direction = direction.normalize()

        self._move_axis(direction.x * self.speed * dt, "x", walls)
        self._move_axis(direction.y * self.speed * dt, "y", walls)

        self.position.x = max(0, min(screen_width - self.size, self.position.x))
        self.position.y = max(0, min(screen_height - self.size, self.position.y))
        self.rect.topleft = (round(self.position.x), round(self.position.y))

    def _move_axis(self, amount, axis, walls):
        if axis == "x":
            previous_position = self.position.x
            self.position.x += amount
        else:
            previous_position = self.position.y
            self.position.y += amount

        self.rect.topleft = (
            round(self.position.x),
            round(self.position.y),
        )

        for wall in walls:
            if self.rect.colliderect(wall):
                if axis == "x":
                    self.position.x = previous_position
                else:
                    self.position.y = previous_position

                self.rect.topleft = (
                    round(self.position.x),
                    round(self.position.y),
                )
                break
```

### `main.py`

```python
import pygame
from pathlib import Path

from player import Player
from enemy import Enemy
from world import World

pygame.init()

WIDTH = 800
HEIGHT = 600
PLAYER_SIZE = 64
ENEMY_SIZE = 48
SPEED = 200

BACKGROUND_COLOR = (18, 20, 32)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Echoes of the Abyss")

clock = pygame.time.Clock()

assets_directory = Path(__file__).parent / "lessons" / "assets"
adventurer_path = assets_directory / "adventurer.jpeg"
enemy_path = assets_directory / "enemy.png"

player = Player(100, 100, PLAYER_SIZE, SPEED, adventurer_path)
enemy = Enemy(200, 200, ENEMY_SIZE, SPEED, enemy_path)

all_sprites = pygame.sprite.Group(player, enemy)
world = World()

running = True

while running:
    dt = clock.tick(60) / 1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    all_sprites.update(keys, dt, WIDTH, HEIGHT, world.walls)

    screen.fill(BACKGROUND_COLOR)
    world.draw(screen)
    all_sprites.draw(screen)
    pygame.display.flip()

pygame.quit()
```
