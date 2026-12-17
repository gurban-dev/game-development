# Echoes of the Abyss: Project-Based Learning Roadmap

This document is the teaching system for the whole course. The student learns each roadmap topic by implementing it in this project. Every meeting uses the same 50-minute clock. Lesson numbers match `lessons/syllabus.md`. A few syllabus lessons are split into two meetings when a honest implementation cannot fit in five minutes. Those continuations keep the same clock. They do not merge or move the time blocks.

The repository to teach from is this directory:

`/home/gurbandev/game-development/echoes-of-the-abyss`

## Where this repository actually is

Inspected from the project directory. The playable game is four Python modules plus lesson materials.

| File | Responsibility in the current code |
|---|---|
| `main.py` | Initializes Pygame, opens an 800×600 window, loads asset paths with `pathlib.Path`, creates `Player`, `Enemy`, and `World`, and runs the frame loop. Each frame computes `dt` from `Clock.tick(60)`, polls `pygame.QUIT`, reads `key.get_pressed()`, calls `all_sprites.update(...)`, fills the background, draws the world, draws the sprite group, and calls `display.flip`. |
| `player.py` | `Player` subclasses `pygame.sprite.Sprite`. It stores a precise `Vector2` position, a scaled `adventurer.jpeg` image, and a `rect`. `update` builds an eight-direction vector, normalizes it, moves with `speed * dt`, and resolves walls on X and then on Y so the character slides. The final clamp uses the width and height arguments, which are still the window size. |
| `world.py` | `World` holds a 16×12 tile map (`0` floor, `1` wall), 50-pixel tile surfaces, and `self.walls`, a list of `pygame.Rect` built from wall cells. `draw` blits every tile at its grid position. There is no separate world size, camera argument, exit, or second room. |
| `enemy.py` | `Enemy` subclasses `Sprite`, draws `lessons/assets/enemy.png`, and patrols horizontally at 80 pixels per second between `x - 60` and `x + 60`. Overlapping a wall reverses `direction`. The constructor still accepts `color`, and `main.py` passes `SPEED` (200) in that position. The enemy ignores that argument and uses its own speed of 80. |
| `lessons/syllabus.md` | The 36-lesson roadmap, nine phases, and nine milestones. |
| `lessons/lesson1.py` through `lesson7.py`, with `_ex` and `_sol` variants | Standalone lesson scripts for the foundation phase. They are practice files. The game itself lives in the modules above. |
| `lessons/lesson8-walkthrough.md` through `lesson11-walkthrough.md` | Instructor scripts already written for modules and sprites, the enemy sprite, enemy patrol plus wall response, and a following camera. |
| `lessons/assets/` | `adventurer.jpeg`, `enemy.png`, `crystal.jpeg`. There is no sprite sheet and no audio file. |

`main.py` creates the enemy at `(200, 200)` with size 48 and adds it to `all_sprites` with the player. The inner wall in the tile map occupies columns 6–9 on several rows, so the patrol can meet a wall.

### What is already implemented

These syllabus outcomes are present in the modules, even where an older walkthrough used a different lesson number:

- A real game loop, delta time, and a clean quit path.
- Four-direction and diagonal movement at a stable speed.
- A `Player` class with image, rectangle, vector position, and per-axis wall collision.
- A data-driven tile room and wall rectangles.
- `pygame.sprite.Sprite` and one `Group` that updates the player and the enemy.
- A patrolling enemy with horizontal wall response and turnaround limits.
- Asset paths resolved from `__file__`, so the game does not depend on the shell’s current directory.

### What is not in the running game yet

- Walking and idle animation. `Player` blits one scaled JPEG. `lessons/lesson7.py` demonstrates image loading in a separate script. The syllabus still lists animation as Lesson 7, and this course still teaches it.
- World dimensions separate from the window. `World` has no `width` or `height`. `Player.update` still names its limits `screen_width` and `screen_height`.
- A camera. `World.draw(screen)` and `all_sprites.draw(screen)` use world coordinates as screen coordinates. `lessons/lesson11-walkthrough.md` specifies the camera. The modules do not implement it yet.
- A second room, exit tiles, or a transition.
- Health, attacks, chasing, projectiles, items, procedural maps, pathfinding, HUD, menus, audio, particles, a boss, saving, tests, display options, packaging, and a portfolio write-up.

### Dependency order from this point

The current code can accept the next features in this order. Later items assume the earlier ones exist.

1. **Camera (Lesson 11).** Movement and collision stay in world coordinates. Drawing subtracts an offset. Room transitions are easier to see once the window can show part of a level, and the same offset must be applied to exits, projectiles, and the HUD’s exception (the HUD stays in screen space).
2. **Rooms and exits (Lesson 12).** A trigger rectangle is a different kind of overlap from a wall. Swapping maps must rebuild `walls` and `exits`. The player has to appear on floor, clear of the new doorway, or the trigger fires again on the next frame.
3. **Health and invulnerability (Lesson 13), then melee (Lesson 14).** Damage needs a health value and a timer before an attack hitbox has anything meaningful to change.
4. **Enemy behavior (Lessons 15 and 17).** The patrol already proves movement and wall response. Chase, contact damage, and a second personality should extend `Enemy`, leaving `Player` keyboard code in `player.py`.
5. **Projectiles (Lesson 16).** They reuse vectors, groups, lifetime cleanup, and the camera draw loop.
6. **Items (Lesson 18), then procedural maps (Lesson 19), then pathfinding (Lesson 20).** Loot can exist on the hand-built rooms first. Generators should emit the same tile IDs and wall list the hand-built world already uses. Pathfinding needs that grid.
7. **HUD (Lesson 21) after there is combat and inventory data to show.** Menus (Lesson 22) wrap the loop in a state. Audio (Lesson 23) and impact (Lesson 24) attach to events that already exist: attack, hurt, pickup, pause.
8. **Boss (Lesson 25), tuning data (Lesson 26), save file (Lesson 27), victory (Lesson 28).** The boss uses the combat objects. Tuning extracts numbers already scattered through classes. The save file should store settings and progression, after those values have a stable shape. Victory uses the menu states.
9. **Debugging (Lesson 29), tests (Lesson 30), display and performance (Lesson 31), accessibility (Lesson 32).** Tests should target functions that return values: damage, inventory, generation, save/load. Those functions need to exist before the test lesson.
10. **Refactor (Lesson 33), package (Lesson 34), portfolio (Lesson 35), independent feature (Lesson 36).**

### Resume point for this cohort

A student who already owns this codebase has finished the spirit of Lessons 1–6, 8, 9, and 10, plus an early enemy that the syllabus originally places in Phase 4. Animation (Lesson 7) is still outstanding. The camera lesson is written and unbuilt.

Use the next meetings in this order:

1. Lesson 11, and build the camera in the real modules.
2. Lesson 12, and connect two rooms.
3. Insert Lesson 7’s two animation meetings before Lesson 14, once room transitions work. Facing direction makes the melee hitbox understandable. Doing animation before the camera also works. Doing it in the middle of the camera lesson does not.
4. Continue at Lesson 13 and follow the syllabus through Lesson 36.

A new student starts at Lesson 1. The early enemy in this repo is a preview. On a from-scratch run, introduce `Enemy` at Lesson 15 and keep Lessons 9–12 focused on the world.

### Technologies the course actually uses

- Python 3, with modules, classes, functions, lists, dictionaries, `pathlib`, `json`, `random`, and later `unittest`.
- Pygame: `display`, `event`, `key`, `time.Clock`, `Vector2`, `Rect`, `Surface`, `image`, `transform`, `draw`, `sprite.Sprite`, `sprite.Group`, `font`, `mixer`, and `mouse` when menus need it.
- Git, used as a checkpoint tool in Lesson 8 and again whenever a milestone is real.
- No extra framework, entity component system, or game engine. Architecture stays as modules and classes until a lesson has a reason to split another file.

## The 50-minute contract

Every meeting uses these blocks. The third topic is a five-minute explanation plus a five-minute implementation, the same pattern as the first two topics with a shorter pair of blocks.

| Time | Activity | What happens |
|---|---|---|
| 00:00–05:00 | Review | Concepts, topics, and tasks from the previous lesson. Short questions first. Then open the file that proves the answer. |
| 05:00–15:00 | Topic 1 | Explain the idea, a small example, and where it lives in this game. |
| 15:00–20:00 | Implement Topic 1 | The student edits the project. Hints stay specific. The finished solution stays closed. |
| 20:00–35:00 | Topic 2 | Second idea, example, and project use. |
| 35:00–40:00 | Implement Topic 2 | A five-minute slice that can compile and run. |
| 40:00–45:00 | Topic 3 | Third idea, example, and project use. |
| 45:00–50:00 | Implement Topic 3 | A five-minute slice. End by running the game. |

If a feature needs more than five minutes of typing, it is split across later implementation blocks or a continuation meeting. The student leaves each meeting with something that runs. Unfinished work becomes the first implementation task of the continuation, after a real five-minute review, and the new material still occupies the later blocks.

When a gate fails, repeat that lesson at the next meeting. Keep the clock. Change the transfer task. Extending the 15-minute block to finish coding breaks the contract for every later lesson.

Environment setup happens before Lesson 1: Python available, Pygame installed, this directory open, `python main.py` understood as the run command. The first five minutes of Lesson 1 review the setup the student already completed, plus the Python ideas they were asked to bring (variables, `if`, `while`, functions at a glance).

## Workflow for every topic

Use this sequence inside each instructional block and its implementation block.

1. **Name the concept and the player-facing reason.** Example: a camera offset exists so a dungeon can be larger than the window.
2. **Show a small example** that fits on the board: one rectangle, one arithmetic line, or a four-cell grid.
3. **Point at the real file** where the idea will live, and at the file that must stay unchanged.
4. **Assign one task** with a visible done condition. The student should be able to say the condition back before editing.
5. **Let the student try** without the reference snippet open. Stay quiet while the attempt is real.
6. **Hint in layers** when they stall: first the responsible file, then the function, then the failing condition, then a single line shape. Give the full snippet only after the attempt or when the clock is about to consume the next explanation.
7. **Review the edit** against the done condition. Ask why that function owns the change.
8. **Run `python main.py`.** Exercise the new behavior and one old behavior that the edit could have broken.
9. **Ask the student to explain the implementation** from memory, then from the screen if the memory account skips a step.
10. **Record the result** in the progress log: pass, hint used, or repeat. Name the exact point the next review must reopen.

Hints should describe the game rule (“the exit tile must stay out of `self.walls`”) before they describe the API.

## How a stage is complete

Copying a working diff is not completion. A stage is complete when the student can do all six of these, in one sitting, on the code they wrote:

1. **Explain** the stage’s concepts in their own words, including why the project uses them.
2. **Implement** the stage’s feature again on a small variation (the transfer task), with hints limited to the goal.
3. **Read their own code** and trace one frame: input or data, update, collision or state change, draw.
4. **Debug** one familiar failure with a hypothesis before changing lines. Examples live in each phase gate.
5. **Justify** one choice: which module owns the behavior, which value is a world coordinate, which number is data rather than a rule.
6. **Demonstrate** the feature in the running game, including the edge the lesson called out.

### Readiness decision

Advance when the progress log shows, for every lesson in the stage:

- the end-of-lesson demo passed on the day, or on a same-week retry;
- the student explained the implementation without reading the reference;
- the stage transfer task passed.

Hold the stage when any lesson’s demo failed twice, or when the student cannot trace one frame through the files they just edited. The next meeting repeats the weakest lesson on the standard clock.

The instructor records progress after every meeting:

| Date | Lesson | Demo | Explanation | Hint level (none / file / function / line) | Transfer note | Reopen next review |
|---|---|---|---|---|---|---|
| | | | | | | |

## Phase design

Each phase lists objectives, topics, the project work, prerequisites, the outcome, and the gate. The meeting-by-meeting script follows in the next section.

### Phase 1 — Python foundations and the first playable room (Lessons 1–4)

**Learning objectives.** The student can describe a frame: poll events, update positions, draw, flip. They can use coordinates, keyboard state, vectors, delta time, rectangles, and overlap tests.

**Topics.** Display setup, the game loop, drawing, held keys, position and speed, screen limits, functions, `Vector2`, normalization, delta time, `Rect`, `colliderect`, resolving one axis at a time.

**Practical application.** A window titled Echoes of the Abyss, a moving adventurer rectangle, then an image-ready rectangle that stops on a small set of wall rectangles.

**Implementation tasks.** Lessons 1–4 below. By the end, movement code for a single rectangle can be handed to a class in Phase 2 without rewriting the rules.

**Prerequisites.** Variables, comparisons, `if`, and `while`. Pygame installed before the first meeting.

**Expected outcome.** Milestone 1: one room’s worth of motion. The character moves in eight directions at a steady speed and stops on walls while sliding along them.

**Assessment.**

- Trace one frame aloud from `tick` to `flip`.
- Predict where a diagonal move lands compared with a cardinal move, and why normalization is what makes those speeds match.
- Transfer task: add a second wall rectangle in a new place and keep sliding intact.
- Debug: the character leaves the window. The student checks the clamp before they change the speed.
- Demo: walk the full border of the window and slide along one wall.

### Phase 2 — Game architecture and visual identity (Lessons 5–8)

**Learning objectives.** The student can put state and behavior on a class, load an image once, choose a frame, and split a program into modules that import one another. They can make a Git commit that contains one milestone.

**Topics.** Classes, attributes, methods, `Surface`, `convert_alpha`, `scale`, `blit`, animation timing, facing, sprite `image`/`rect`, modules, `Group`, Git status/diff/commit.

**Practical application.** `Player` owns its picture and movement. The main file owns the loop. A sprite group updates and draws members. The adventurer shows facing and a simple walk or idle change.

**Implementation tasks.** Lessons 5, 6, 7, 7 continued, and 8.

**Prerequisites.** Phase 1 gate. For this repository, Lessons 5, 6, and 8 are already in the modules. Still run Lesson 7 before melee facing matters, and use Lesson 8’s Git habit at the next milestone even if the first module split already happened.

**Expected outcome.** Milestone 2: a visible adventurer, animated at a basic level, with `main.py` delegating to modules.

**Assessment.**

- Explain why `main.py` should call `player.update` and why the class holds `position`.
- Transfer task: change the sprite size in one place and show that the rectangle still matches the image.
- Debug: a black box around the JPEG. The student traces `load` → `convert_alpha` → `scale` and can say what each step returns.
- Explain the decision to draw through `self.image` so a later `Group` can draw the same object.
- Demo: idle while still, walk while moving, face left and right.

The current assets are single images, not a strip of frames. Lesson 7 builds a two-frame cycle from that fact: the loaded surface and a horizontally flipped copy, plus a one-pixel vertical bob on the second frame. That keeps animation inside the project without waiting for new art. A real strip can replace the two surfaces later if the student draws one. The draw call stays the same.

### Phase 3 — Dungeon exploration and camera (Lessons 9–12)

**Learning objectives.** The student can read a tile grid, turn wall IDs into rectangles, keep motion in world coordinates, draw with a camera offset, and move the player between two rooms through a trigger.

**Topics.** Two-dimensional lists, tile IDs, surfaces per ID, wall generation, axis-separated collision against many rectangles, world size versus window size, camera follow and clamp, `blit` destinations, trigger rectangles, room data, rebuilding collision after a map swap.

**Practical application.** The existing `World` grid, the existing per-axis player collision, a 600×400 view of the 800×600 dungeon, then a second room reached through a doorway tile.

**Implementation tasks.** Lessons 9–12. In this repository Lessons 9 and 10 are already in `world.py` and `player.py`. Teach them as review if the cohort built them, and spend live meetings on 11 and 12.

**Prerequisites.** Phase 2 gate. Camera math assumes the player already moves inside a world that can be larger than the window.

**Expected outcome.** Milestone 3: two connected rooms, solid tiles, sliding collision, and a camera that follows the player and stops at the level edges.

**Assessment.**

- Point at a pixel and say whether a given number is a world coordinate or a screen coordinate.
- Transfer task: move the doorway to another floor-adjacent wall cell and update the arrival spot so the player does not re-trigger it.
- Debug: the dungeon scrolls and the player sprite stays glued to world coordinates on the screen. The student checks that sprite drawing subtracts the offset and that `rect` itself was left in world space.
- Explain why an exit rectangle is absent from `self.walls`.
- Demo: walk to the far side of room A, pass through the exit, appear in room B, return, and slide on a wall in both rooms.

### Phase 4 — Combat and enemy AI (Lessons 13–16)

**Learning objectives.** The student can model health, a hurt cooldown, a short-lived hitbox, an enemy that decides differently from the player, and a projectile with a finite life.

**Topics.** Clamped attributes, timers using `dt`, `KEYDOWN` versus held keys, hitboxes placed from facing, enemy state, pursuit, contact damage, `Group` membership for short-lived objects, knockback as a one-shot velocity change.

**Practical application.** The player can lose health, swing, and shoot. The existing patrol enemy gains health and a chase range. Contact hurts the player. A projectile can hit the enemy and push it.

**Implementation tasks.** Lessons 13–16. The enemy module already exists here, so Lesson 15 adds behavior and health to that class and removes the unused `color` parameter when the constructor is touched for a real reason.

**Prerequisites.** Phase 3 gate. Attacks and chase use world rectangles. Drawing them uses the camera path from Lesson 11.

**Expected outcome.** Milestone 4: a combat prototype. The player can be hurt, can strike, can shoot, and can defeat the enemy. The enemy can close distance and deal contact damage.

**Assessment.**

- Explain why an attack uses a key-down event and movement uses held keys.
- Transfer task: change melee reach by one tile and show the hitbox still faces the walking direction.
- Debug: one swing deals damage on every overlapping frame. The student points at the per-swing flag or the enemy’s hurt timer.
- Explain why projectiles live in their own group.
- Demo: miss a swing, land a swing, take contact damage during invulnerability and show that the second hit is ignored, then defeat the enemy with a projectile and watch knockback.

### Phase 5 — Roguelike systems and progression (Lessons 17–20)

**Learning objectives.** The student can express behavior as states, represent items as data, grow a dungeon with a seed, and search a grid for a path.

**Topics.** State names and transitions, a second enemy personality, item dictionaries, inventory lists, weighted loot, `random.seed`, carving rooms, connecting rooms in construction order, tile coordinates, neighbor cells, breadth-first search, walking the path one step at a time.

**Practical application.** Two different enemies, a crystal pickup using `lessons/assets/crystal.jpeg`, a generated floor that still produces `tile_map` and `walls`, and an enemy that follows a path around the inner walls.

**Implementation tasks.** Lessons 17, 17 continued, 18, 19, 19 continued, 20, and 20 continued.

**Prerequisites.** Phase 4 gate. Generation must emit the same tile IDs Lesson 9 defined. Pathfinding consumes those IDs.

**Expected outcome.** Milestone 5: a run can contain a generated layout, a collected item, and an enemy that walks around obstacles toward the player.

**Assessment.**

- Explain what a seed changes and what it keeps stable.
- Transfer task: add a third loot entry to the weighted table and show it can appear.
- Debug: the generated map has two rooms and no way between them. The student checks that each room is connected to the next during construction.
- Explain why breadth-first search uses tile coordinates while movement still uses pixels.
- Demo: the same seed rebuilds the same rooms. A different seed changes them. The pathing enemy reaches the player around a wall. The crystal moves from the floor into the inventory.

### Phase 6 — Interface, audio, and game feel (Lessons 21–24)

**Learning objectives.** The student can present game state on screen, separate menu flow from play, attach sound to events, and add feedback that does not alter the combat rules.

**Topics.** `font.Font`, screen-space HUD drawing, health bars, state strings, mouse or key menu input, `mixer.Sound`, music, particle lists, floating numbers, screen shake that decays with `dt`.

**Practical application.** Health, room name, and equipment visible during play. A title, pause, and game-over flow. Sounds for attack, hurt, and pickup, plus a music loop. Hits spawn particles and a damage number. The camera shakes briefly.

**Implementation tasks.** Lessons 21–24. There are no audio files in the tree today. Before Lesson 23, place short `.wav` or `.ogg` files in `lessons/assets/` (attack, hurt, pickup, music). The student’s code loads them with `Path`, the same way images load. If a file is missing, the game should keep running and skip that sound. That check is part of the lesson, because a missing asset will otherwise close the window on the first frame.

**Prerequisites.** Phase 5 gate. The HUD needs health and inventory values. Menus need a running loop worth pausing. Juice needs collisions that already resolve.

**Expected outcome.** Milestone 6: a player can read the situation, start and stop a run, hear it, and see a hit land.

**Assessment.**

- Explain why the HUD is drawn after the camera offset is applied to the world, using screen coordinates.
- Transfer task: add one HUD line for enemy health or crystal count.
- Debug: pause freezes the picture and the character keeps moving. The student finds the update call that still runs during pause.
- Explain why particles store a remaining lifetime.
- Demo: start from the title, pause and resume, pick up the crystal and hear it, get hit and see the number and shake, die and reach game over.

### Phase 7 — Boss encounter and a complete run (Lessons 25–28)

**Learning objectives.** The student can build a multi-step opponent, move balance numbers into data, persist a small validated save, and finish a run with a win, a loss, and a restart.

**Topics.** Boss phases, timed attack patterns, data tables for health and damage, weighted rewards, `json` serialization, missing-file and bad-file handling, victory conditions, run reset.

**Practical application.** An abyssal guardian with two attacks and a phase change. A `balance` dictionary the designer can edit. `save.json` for volume and a progress flag. A victory screen when the guardian is defeated and the player takes the final exit. Restart returns to a fresh run.

**Implementation tasks.** Lessons 25, 25 continued, 26, 27, and 28.

**Prerequisites.** Phase 6 gate. The boss reuses health, projectiles or hitboxes, and states. The victory screen reuses the menu state. The save file should be designed after the settings it stores exist.

**Expected outcome.** Milestone 7: start, explore, fight, collect, defeat the boss, win or lose, play again.

**Assessment.**

- Explain how phase two is chosen from health, and what the two attacks do.
- Transfer task: change one boss number in the data table and show the fight changed without editing the attack method.
- Debug: a broken `save.json` prevents startup. The student shows the fallback defaults.
- Explain which values persist and which values reset every run, and why the current room’s enemies reset.
- Demo: win, lose, restart, and reload the game with the saved volume still applied.

### Phase 8 — Reliability, testing, and polish (Lessons 29–32)

**Learning objectives.** The student can reproduce a bug before fixing it, test a pure rule without opening a window, measure a simple performance symptom, and add one accessibility switch that changes a real behavior.

**Topics.** Reproduction steps, logging, assertions, extracting pure functions, `unittest`, frame timing display, fullscreen, sprite cleanup, HUD scale, a control dictionary, a reduce-motion flag.

**Practical application.** One planted bug found and fixed. Tests for damage, inventory, and save/load. An FPS readout, a fullscreen toggle, a cap on particles or projectiles. A larger HUD option, remappable movement keys, and a switch that disables shake.

**Implementation tasks.** Lessons 29–32.

**Prerequisites.** Phase 7 gate. Tests are written against functions that already have stable inputs and outputs. If damage or saving is still trapped inside `update`, Lesson 30 begins by extracting the function, which is Topic 1 of that lesson.

**Expected outcome.** Milestone 8: a release candidate the student can start, configure, and trust on the paths the tests cover.

**Assessment.**

- Given a new symptom, the student writes reproduction steps before editing.
- Transfer task: add one test for a boundary the existing tests skip (damage exactly equal to remaining health, or an empty inventory).
- Debug: fullscreen uses the wrong resolution. The student compares the window size passed to `set_mode` with the camera’s width and height.
- Explain why a control dictionary is data the update method reads.
- Demo: run the tests from the command line, toggle fullscreen, toggle large HUD text, and show shake absent when reduce-motion is on.

### Phase 9 — Publishing and independent assessment (Lessons 33–36)

**Learning objectives.** The student can describe module responsibilities, make one structural improvement, run the game from a clean copy, document how to play it, and add a small feature they planned themselves.

**Topics.** Responsibility boundaries, extracting a camera or collision helper, dependency listing, asset paths, a run checklist, README sections, credits, a student-chosen feature sliced into plan, code, and explanation.

**Practical application.** A short architecture note in the module that changed. A camera function or shared collision helper extracted because both player and enemy need it. `requirements.txt` with Pygame. A README with controls and credits. One new feature the student designs: a third enemy, a new item effect, or a new room trap.

**Implementation tasks.** Lessons 33–36. Lesson 36 keeps the clock and uses the blocks for the student’s feature. It does not introduce three unrelated syllabus topics.

**Prerequisites.** Phase 8 gate.

**Expected outcome.** Final milestone: someone else can start the game from the instructions, and the student can plan, build, debug, and explain a feature that was not in the syllabus script.

**Assessment.**

- Draw the modules and say what each is allowed to know.
- Transfer task: the independent feature itself. The instructor supplies the constraint (size and which files may change) and does not supply the design.
- Debug: a failure inside the new feature, diagnosed by the student with a hypothesis first.
- Explain the design aloud, including what they left for later.
- Demo: a clean run from the documented command, then the new feature working once.

## Lesson plans

Review questions are asked before the file is opened. Implementation tasks name the file, the done condition, and the old behavior to re-check. “Explain” is what the instructor teaches in that block.

### Lesson 1 — Enter the Abyss

**Prerequisites.** Python installed, Pygame installed, a file they can run.

**Review (0:00–5:00).** Ask where a window’s origin sits, what a variable stores, and what a loop repeats. Reopen whatever notes they used during setup. Done when they can state that `(0, 0)` is the top-left and that y increases downward in this library.

**Topic 1 (5:00–15:00).** Explain `pygame.init`, `display.set_mode`, and `display.set_caption`. Example: a point at `(10, 20)` is 10 pixels right and 20 pixels down. In this project the window is the abyss, 800 by 600, background `(18, 20, 32)` as in `main.py`.

**Implement 1 (15:00–20:00).** In the file that will become `main.py`, open that window with that title and fill it once. Done when a dark window appears with the game title. If they are already past this in the repo, the task is to find those three calls and say what each returns or changes.

**Topic 2 (20:00–35:00).** Explain a frame loop and the event queue. Example: one `QUIT` event should assign `running = False`. Show `pygame.event.get()` and why the loop must keep polling or the window stops responding.

**Implement 2 (35:00–40:00).** Add `running` and the `for event` loop. Done when the window stays up and the close button ends the program, followed by `pygame.quit()`.

**Topic 3 (40:00–45:00).** Explain `Clock.tick`, `draw.rect`, and `display.flip`. Example: draw a 64×64 rectangle at `(100, 100)` every frame after filling the background, then flip. Filling first is what erases the previous frame.

**Implement 3 (45:00–50:00).** Draw the adventurer placeholder every frame at 60 frames per second. Done when the rectangle is steady on the dark background and the close button still works.

**End state.** A window, a loop, a rectangle, a clean quit.

**Next review.** What `init`, `set_mode`, `event.get`, `tick`, `fill`, `draw.rect`, and `flip` each do, in order.

### Lesson 2 — The First Movement

**Review (0:00–5:00).** Ask for the frame order from Lesson 1. Student finds each call in the file.

**Topic 1 (5:00–15:00).** Explain `key.get_pressed()` as a snapshot of keys held this frame, different from a one-shot `QUIT` event. Example: four `if` statements for the arrow keys, each changing `x` or `y`.

**Implement 1 (15:00–20:00).** Read the arrow keys inside the loop. Done when holding Right increases the rectangle’s x and the other arrows change the matching coordinate. Releasing the key stops the change.

**Topic 2 (20:00–35:00).** Explain position, speed, and “pixels this frame.” Example: `x = x + speed` with `speed` stored in a name, not copied into four places. Use a modest integer speed for this meeting. Delta time arrives in Lesson 3, and the instructor should say that this speed is temporary so the next lesson has a visible problem to solve.

**Implement 2 (35:00–40:00).** Store `speed` and apply it on each held direction. Done when one named speed controls all four directions.

**Topic 3 (40:00–45:00).** Explain screen limits. Example: `x` cannot be below `0` or above `WIDTH - rect_width`. Same idea for `y`.

**Implement 3 (45:00–50:00).** Clamp the rectangle after movement. Done when the rectangle stops at all four window edges and still moves inside them.

**End state.** Arrow keys move one rectangle and it stays inside the window.

**Next review.** Why `get_pressed` belongs inside the loop, and what the clamp is protecting.

### Lesson 3 — Eight Directions

**Review (0:00–5:00).** Ask which function reads held keys, and what happens at the window edge. Student demonstrates both.

**Topic 1 (5:00–15:00).** Explain functions as named steps. Example: a `move(keys)` function that receives the keyboard snapshot and returns nothing because it changes the rectangle’s position. This gives Lesson 5 a method to grow into.

**Implement 1 (15:00–20:00).** Move the key handling into a function called from the loop. Done when behavior matches Lesson 2 and the loop body reads as a short sequence of calls.

**Topic 2 (20:00–35:00).** Explain `pygame.Vector2` and the diagonal problem. Example: holding Right and Down adds speed on both axes, so the diagonal covers more ground. Show `length()` on `(1, 1)` versus `(1, 0)`.

**Implement 2 (35:00–40:00).** Build a direction vector from the four keys. Done when the vector is `(0, 0)` with no keys, and a non-zero vector when a key is held. Movement may still use the old speed line until Topic 3.

**Topic 3 (40:00–45:00).** Explain `normalize()` and `dt = clock.tick(60) / 1000`. Example: a unit vector times speed times seconds. Skip `normalize` when `length()` is 0.

**Implement 3 (45:00–50:00).** Apply `direction.normalize() * speed * dt` when the vector has length. Done when diagonal movement matches cardinal speed closely, and movement still stops at the edges.

**End state.** Eight-direction movement whose speed does not depend on “how fast the loop happens to be” within the 60 FPS cap.

**Next review.** Why `(1, 1)` needs normalizing, and what `dt` is in seconds.

### Lesson 4 — The First Walls

**Review (0:00–5:00).** Ask the student to compute a one-frame move to the right with speed 200 and `dt` of 0.016, approximately. Then ask what `normalize` returns for a pure right vector.

**Topic 1 (5:00–15:00).** Explain `pygame.Rect` as position plus size. Example: the player rectangle and one wall rectangle. Show `topleft`, `width`, and `height`.

**Implement 1 (15:00–20:00).** Represent the character and one interior wall as rectangles. Draw both. Done when a wall is visible and the character still moves.

**Topic 2 (20:00–35:00).** Explain `colliderect`. Example: if the proposed rectangle overlaps the wall, put the position back to the value from before this frame’s move.

**Implement 2 (35:00–40:00).** Save the position, move, and revert the whole move on overlap. Done when the character cannot pass through that wall. Sliding may stick on corners. That limitation is the reason for Topic 3.

**Topic 3 (40:00–45:00).** Explain axis separation. Example: move x, test, revert x only; then move y, test, revert y only. A character walking into a corner keeps the axis that was free.

**Implement 3 (45:00–50:00).** Split the Lesson 3 move into two axis steps against a list of two wall rectangles. Done when the character slides along a wall and stops at the window edges.

**End state.** Milestone 1 is playable as rectangles.

**Next review.** What a `Rect` stores, what `colliderect` answers, and why the two axes are tested separately.

**Gate for Phase 1.** Transfer task: add a third wall. Demo the slide. Oral trace of one frame.

### Lesson 5 — The Adventurer

**Review (0:00–5:00).** Ask the student to describe axis separation without looking, then point at the two tests in the code.

**Topic 1 (5:00–15:00).** Explain a class as the character’s data and actions together. Example: `Player.__init__` stores position, speed, size, and a rectangle. `self` is the particular adventurer.

**Implement 1 (15:00–20:00).** Create `class Player` with `__init__` and those attributes. Done when constructing `Player(100, 100, 64, 200)` succeeds. Movement can stay in the old function for the next few minutes.

**Topic 2 (20:00–35:00).** Explain methods. `update` applies input and collision. `draw` puts the rectangle on the screen. Example: the loop should read `player.update(keys, dt, walls)` and `player.draw(screen)`.

**Implement 2 (35:00–40:00).** Move the movement and collision code into `update`. Done when the loop no longer changes `x` and `y` itself and the character still slides on walls.

**Topic 3 (40:00–45:00).** Explain why drawing belongs beside the data it draws. The method receives `screen` because the class does not own the window.

**Implement 3 (45:00–50:00).** Move the rectangle draw into `Player.draw` and call it after the background fill. Done when the only character draw in the loop is `player.draw(screen)`.

**End state.** One `Player` object owns its motion and its rectangle.

**Next review.** What `__init__`, `update`, and `draw` each do, and which values are attributes.

### Lesson 6 — Pixel Art Awakens

**Review (0:00–5:00).** Ask which method moves the player and which method draws it. Student answers, then shows the two definitions.

**Topic 1 (5:00–15:00).** Explain `pathlib.Path` and paths relative to the file. Example from the current game: `Path(__file__).parent / "lessons" / "assets" / "adventurer.jpeg"`. This still works when the shell starts in another directory.

**Implement 1 (15:00–20:00).** Build that path and print it before the loop, then remove the print. Done when the printed path points at the real JPEG.

**Topic 2 (20:00–35:00).** Explain `image.load`, `convert_alpha`, and `transform.scale`. Example: load once in `__init__`, after the display exists, scale to `size` by `size`. `convert_alpha` keeps transparency and matches the display format. The JPEG in this repo has no transparent pixels. The call still belongs here so a later PNG works, and Lesson 6’s standalone script already teaches the difference.

**Implement 2 (35:00–40:00).** Store `self.image` from that pipeline and set `self.rect` from `self.image.get_rect(topleft=...)`. Done when the image exists before the loop starts. The old rectangle may still be what `draw` paints until Topic 3.

**Topic 3 (40:00–45:00).** Explain `blit`. Example: `screen.blit(self.image, self.rect)` copies the stored picture to the window at the rectangle’s position.

**Implement 3 (45:00–50:00).** Draw the image and stop drawing the placeholder rectangle for the player. Done when the adventurer picture moves and collides as the rectangle did, including wall sliding.

**End state.** The moving character is the scaled adventurer image.

**Next review.** The load pipeline order, and why it runs in `__init__` rather than every frame.

### Lesson 7 — Bringing Sprites to Life, part 1

**Review (0:00–5:00).** Ask for the three image steps and where they live. Student shows `Player.__init__`.

**Topic 1 (5:00–15:00).** Explain animation as an index that changes over time. Example: two surfaces, index `0` or `1`, and a timer that flips the index after `0.15` seconds. No new art: surface 0 is the loaded image. Surface 1 is a copy shifted visually by drawing the same image one pixel higher later, or a second surface prepared in `__init__`.

**Implement 1 (15:00–20:00).** Add `self.frames` as a two-item list, `self.frame_index = 0`, and `self.frame_timer = 0`. Store the loaded image as frame 0 and a copy as frame 1. Done when both frames exist and the sprite still draws frame 0.

**Topic 2 (20:00–35:00).** Explain state. `"idle"` when the direction length is 0, `"walk"` otherwise. The timer should advance in the walk state. Example: a one-line branch on `direction.length()`.

**Implement 2 (35:00–40:00).** Set `self.state` from the direction already computed in `update`. Done when a temporary `print` shows `idle` at rest and `walk` while a key is held, then remove the print.

**Topic 3 (40:00–45:00).** Explain the timer. Add `dt` to `frame_timer` while walking. When it passes `0.15`, subtract `0.15` and set `frame_index` to `1 - frame_index`. Set `self.image` to the current frame at the end of `update` so later group drawing stays correct.

**Implement 3 (45:00–50:00).** Advance frames while walking and hold frame 0 while idle. Done when the picture changes during movement and settles when the keys are released. Collision behavior stays as it was.

**End state.** Two-frame walk and a stable idle, before facing.

**Next review.** What `state`, `frame_index`, and `frame_timer` store.

This meeting deliberately skips facing and `transform.flip`. Those are the continuation.

### Lesson 7 continued — Facing and a stable animation frame

**Review (0:00–5:00).** Ask when the frame index changes, and when it must stay on the idle frame. Student shows the timer branch.

**Topic 1 (5:00–15:00).** Explain facing. The source image faces one way. `transform.flip(surface, True, False)` mirrors it horizontally. Flipping every frame allocates a new surface. Prepare a left-facing copy of each frame once in `__init__`.

**Implement 1 (15:00–20:00).** Build `self.frames_left` by flipping each frame. Done when both lists have two surfaces and the character still walks.

**Topic 2 (20:00–35:00).** Explain a facing attribute. Set `self.facing = 1` when `direction.x > 0` and `self.facing = -1` when `direction.x < 0`. Leave it unchanged when `direction.x == 0`, so the character keeps looking the way they last moved, including during idle and during pure vertical movement.

**Implement 2 (35:00–40:00).** Update `self.facing` from `direction.x`. Done when a print or a later draw choice can show the last horizontal direction after the key is released. Remove any print before the meeting ends.

**Topic 3 (40:00–45:00).** Explain the draw choice: pick `frames` or `frames_left` from `facing`, then pick the index. Assign that surface to `self.image`. Keep `self.rect` sized to the image. Both frames share the same size in this project, so the rectangle’s size stays put and only `topleft` follows position.

**Implement 3 (45:00–50:00).** Select the surface from facing and frame index. Done when the adventurer faces left and right, idles in the last facing, and still collides.

**End state.** Lesson 7’s syllabus goal, adapted to the real JPEG: facing plus a two-frame cycle.

**Next review.** Why flipped frames are built once, and why facing survives a vertical-only move.

### Lesson 8 — Modules, sprites, and a Git checkpoint

**Review (0:00–5:00).** Ask which list supplies the current picture, and what `facing` stores while the player walks upward.

**Topic 1 (5:00–15:00).** Explain modules and imports. `player.py` defines `Player`. `main.py` imports that name and keeps the loop. Example: `from player import Player`.

**Implement 1 (15:00–20:00).** Move the class into `player.py` if it is still in `main.py`. In this repository that move is already done. The student’s task is then to draw the import arrow: which names `main.py` uses from `player.py`, and which names stay private to the class. Done when they can add a one-line comment in `main.py` that states the file’s job, or remove it if comments are unwanted, after they have said the job aloud. Prefer the oral explanation plus a working import over new comments.

**Topic 2 (20:00–35:00).** Explain `pygame.sprite.Sprite`. A group can update and draw members that own `image` and `rect`. The group does not know about walls. Wall checks stay inside `Player.update`. Example: `all_sprites = pygame.sprite.Group(player)` and `all_sprites.update(...)`.

**Implement 2 (35:00–40:00).** Inherit from `Sprite`, call `super().__init__()`, and update through the group. Done when `all_sprites.update` runs the player and the window still shows movement and walls. If `World` is already present, pass `world.walls` through the group arguments exactly as `main.py` does now.

**Topic 3 (40:00–45:00).** Explain a checkpoint: `git status`, `git diff`, and a commit whose message says why this milestone exists. The student should look at the diff and recognize their milestone.

**Implement 3 (45:00–50:00).** Show status and diff. Done when the student can say which files belong in the checkpoint. The instructor commits only if the student has been asked to commit. The course rule stands: a commit happens when the student or the teacher explicitly wants that checkpoint, and the message names the milestone.

**End state.** Milestone 2’s structure: modules, a sprite-capable player, a group, and a reviewed diff.

**Next review.** What the group calls on each sprite, and what it deliberately leaves to `Player.update`.

**Gate for Phase 2.** Transfer task: construct the player at a different start coordinate and show image, facing, and collision still agree. Oral explanation of `main.py` versus `player.py`.

### Lesson 9 — The Dungeon Tiles

**Review (0:00–5:00).** Ask what `image` and `rect` are for, and what the group does not do about walls.

**Topic 1 (5:00–15:00).** Explain a tile map as a list of rows, each row a list of IDs. In this project `0` is floor and `1` is wall. `TILE_SIZE` is 50. Example: column 3, row 2 is pixel `(150, 100)`.

**Implement 1 (15:00–20:00).** Put the map from `world.py` into a `World` class if it is not there, or, for a from-scratch student, type a smaller 8×6 map with a solid border. Done when `len` of a row and `len` of the map can be stated as columns and rows.

**Topic 2 (20:00–35:00).** Explain one `Surface` per tile ID, stored in a dictionary. Draw by enumerating rows and columns and blitting `column * TILE_SIZE`, `row * TILE_SIZE`.

**Implement 2 (35:00–40:00).** Create the floor and wall surfaces the way `world.py` does, with a filled rect and an outline, and blit them from the IDs. Done when the grid is visible behind the player.

**Topic 3 (40:00–45:00).** Explain collision data separate from pictures. Walk the same grid. For each wall ID, append a `Rect`.

**Implement 3 (45:00–50:00).** Build `self.walls` and pass it into the player update. Done when border walls and the inner wall block the player, and floor tiles do not.

**End state.** The room is data. Pictures and wall rectangles both come from that data.

**Next review.** How a column and row become a pixel position, and which IDs become rectangles.

In this repository this lesson is already implemented. Use the meeting to have the student rebuild `self.walls` on paper for one row and then find the matching loop.

### Lesson 10 — Collision Without Cheating

**Review (0:00–5:00).** Ask which IDs create rectangles and where those rectangles are stored.

**Topic 1 (5:00–15:00).** Explain a full-move revert versus a per-axis revert when many rectangles exist. Example: the inner wall in rows 3–7 of `world.py`. Walking diagonally into its corner should keep the free axis.

**Implement 1 (15:00–20:00).** Confirm `Player.update` moves x, tests every wall, reverts x, then does the same for y. In this repo that code is present. The task is to add a temporary visual: draw each wall rect’s outline in a debug color for one run, then remove it. Done when the student can point at the inner wall’s rectangles on screen and in the list.

**Topic 2 (20:00–35:00).** Explain the precise position versus the integer rectangle. `Vector2` keeps fractions. `rect` is rounded for collision and drawing. Show the two lines in `player.py` that write `rect.topleft` after each axis.

**Implement 2 (35:00–40:00).** After a revert, the position and the rectangle must match. Done when the student can show both assignments inside each collision branch and can say what would drift if one assignment were missing.

**Topic 3 (40:00–45:00).** Explain an enemy as a second sprite that shares the wall list and does not share the keyboard. The current `Enemy` patrol is the project example: horizontal motion, reverse on a wall, reverse at `left_limit` and `right_limit`.

**Implement 3 (45:00–50:00).** If the enemy does not exist yet, add a sprite that moves only on x and reverses when `colliderect` hits a wall. If it already exists, the task is to predict its turnaround pixel for a start x of 200 and then watch it. Done when the enemy patrols, turns at the limits, and turns early if a wall is closer.

**End state.** Player sliding is reliable. An enemy can share `world.walls`.

**Next review.** The order of the two axis tests, and the enemy’s two different reasons for flipping `direction`.

### Lesson 11 — Beyond the Screen

This is the next unbuilt lesson for the current modules. `lessons/lesson11-walkthrough.md` is the longer read-aloud version. This plan is the 50-minute cut.

**Review (0:00–5:00).** Ask why player collision runs on x and then on y. Ask what `world.walls` contains. Student points at both loops.

**Topic 1 (5:00–15:00).** Explain world coordinates versus window size. The map is 16×50 by 12×50, so the dungeon is 800×600. The window becomes 600×400 so there is dungeon off-screen. Example: `self.width = len(self.tile_map[0]) * TILE_SIZE`. The player clamp must use world size. The window size is only for the display and the camera.

**Implement 1 (15:00–20:00).** Add `World.width` and `World.height` after the map is assigned. Set `SCREEN_WIDTH` and `SCREEN_HEIGHT` to 600 and 400 and pass them to `set_mode`. Rename the player clamp parameters to `world_width` and `world_height` and pass `world.width` and `world.height`. Done when the player can walk into world coordinates past 600×400 and still stop on the outer walls. The draw will look wrong until Topic 2 and Topic 3. Tell the student that mismatch is expected for the next few minutes.

**Topic 2 (20:00–35:00).** Explain the camera offset. `screen_position = world_position - camera_offset`. Example: world `(300, 200)` with offset `(100, 50)` draws at `(200, 150)`. `World.draw` must take the offset and subtract rounded components when it blits. Pygame clips tiles that hang off the window.

**Implement 2 (35:00–40:00).** Change `draw` to accept `camera_offset` and blit at `(world_x - camera_x, world_y - camera_y)`. In `main.py`, pass `pygame.Vector2(0, 0)` for now. Done when the call accepts the argument and the dungeon still draws. Scrolling comes in Topic 3.

**Topic 3 (40:00–45:00).** Explain follow and clamp. The offset that centers the player is `player.rect.centerx - SCREEN_WIDTH / 2`, and the same for y. Clamp each component with `max(0, min(world_size - screen_size, offset))`. For this map and window the offset runs from 0 to 200 on each axis. `Group.draw` cannot take an offset. Draw sprites with `sprite.rect.move(-camera_x, -camera_y)` so the stored `rect` stays in world space for collision.

**Implement 3 (45:00–50:00).** After `update`, compute and clamp `camera_offset`, draw the world with it, and replace `all_sprites.draw` with the offset loop. Done when walking right or down holds the player near the middle until the dungeon edge, walls still block, and the enemy patrols in world space while appearing at the shifted screen position.

**End state.** A following camera. Collision rectangles remain world coordinates.

**Next review.** The subtraction that converts world to screen, the clamp range 0 to 200 for this map, and why `rect.move` is used instead of editing `sprite.rect`.

**Instructor reference, after the attempt.** The draw loop and clamp are written out in `lessons/lesson11-walkthrough.md`. Use that file as the post-attempt reference, not as the script that replaces this clock.

### Lesson 12 — Rooms and Exits

**Prerequisites.** Lesson 11 is in the modules: world size, camera argument, player clamped to the world, sprites drawn with an offset.

**Review (0:00–5:00).** Ask for the world-to-screen subtraction. Ask what happens to `player.rect` during a camera move. The student should say the rectangle stays in world space and only the blit destination changes. Open `world.py` `draw` and the sprite loop in `main.py` to confirm.

**Topic 1 (5:00–15:00).** Explain a trigger. A wall rectangle means “undo the move.” An exit rectangle means “a rule fires,” and the move stays valid. Example: tile ID `2` on a border cell, drawn in a distinct color, appended to `self.exits`, left out of `self.walls`. If the exit is also a wall, the player can never stand on it and the transition never runs.

Use the current 16×12 map as room A. Change the right-hand wall cell on row 6 from `1` to `2` (0-based row index 6, column 15). That cell sits on a row that is otherwise floor inside the room, so the player can walk into the doorway.

**Implement 1 (15:00–20:00).** Add `EXIT = 2`, a third tile surface, and `self.exits`. Build exit rects in the same loop that builds walls. Done when a doorway is visible on the right edge, the player can overlap it, and that cell does not stop movement. Floor and wall collision elsewhere stay as they were.

**Topic 2 (20:00–35:00).** Explain a room as data the world can load. A second 16×12 map, room B, has its doorway on the left border at row 6, column 0, and a different interior wall so the swap is obvious. Loading a room assigns `tile_map`, recomputes `width` and `height`, and rebuilds `walls` and `exits`. Rebuilding matters: the old rectangles would still block the new floor.

Both rooms stay 800×600 so the Lesson 11 camera clamp remains valid. A later transfer task can change a room’s size.

Example shape for the loader, which the student should write after seeing the idea on the board:

```python
def load_room(self, tile_map):
    self.tile_map = tile_map
    self.width = len(tile_map[0]) * self.TILE_SIZE
    self.height = len(tile_map) * self.TILE_SIZE
    self._build_collision()
```

`_build_collision` is the existing wall loop, extended to fill `exits` and to clear both lists at the start.

**Implement 2 (35:00–40:00).** Add the room B map and `load_room`. Call it once from `__init__` with room A so startup behavior stays the same. Done when the game still shows room A and `load_room(room_b)` could be called without a name error. The student should not wire the trigger yet.

**Topic 3 (40:00–45:00).** Explain the transition. After sprites update, if `player.rect` overlaps an exit, load the other room and place the player on floor several tiles inside the arrival doorway. Room A’s exit sends the player to about column 2, row 6 of room B. Room B’s exit sends the player to about column 13, row 6 of room A. Those spots are clear of the exit rect, so the next frame does not immediately travel back.

The enemy’s world position must be set to a floor cell in the new room, and its patrol limits rebuilt from that x, or it keeps patrolling the previous room’s coordinates. A small `set_patrol(x, y)` on `Enemy` is the right place. The camera needs no special case if both rooms share a size: the next offset calculation follows the player’s new center.

Do this check in `main.py`, after `update` and before drawing. `Player.update` keeps its wall job. The main file already decides which room exists.

**Implement 3 (45:00–50:00).** Track `current_room`. On overlap, load the other map, move the player with the existing position-and-rect assignment, and retarget the enemy. Done when the player can walk into the right-hand doorway, appear in room B, walk back, and still collide with each room’s own walls. The camera follows in both rooms.

**End state.** Milestone 3. Two hand-built rooms, a doorway trigger, collision rebuilt per room, camera still valid.

**Next review.** Why exits are absent from `self.walls`, why collision lists are rebuilt, and why the arrival tile is not the doorway tile.

**Hints, in order.** Which list must stay empty of exits. Which method should clear and refill the lists. Which coordinates are safe arrival spots. Only then a single assignment line.

**Debug this meeting often produces.**

- Instant flicker between rooms: the spawn rectangle still overlaps the new exit.
- Invisible collision in room B: `load_room` swaps the map and leaves the old `walls` list.
- The enemy vanishes or sticks: its position is still in room A, or it spawned inside a wall and reversed forever.
- The player sprite and the tiles disagree: one of them skipped the camera offset.

**Transfer task for the phase gate.** Move room A’s doorway to a different row and fix room B’s arrival so the player still appears on floor, clear of the trigger.

**Gate for Phase 3.** That transfer task, plus the coordinate question from the Lesson 12 review, plus a demo of a round trip and a wall slide in both rooms.

### Lesson 13 — Health and Damage

**Review (0:00–5:00).** Ask why the arrival position is several tiles inside the door. Student demonstrates one round trip.

**Topic 1 (5:00–15:00).** Explain health as attributes: `health` and `max_health`. A change goes through a method so the value can be clamped. Example: `take_damage(amount)` subtracts and then sets `health = max(0, self.health)`.

**Implement 1 (15:00–20:00).** Add health 5 to `Player` and `take_damage`. Done when a one-line temporary call from the loop reduces health, printed once, and health never prints below 0. Remove the temporary call after the check, or leave a single debug key if Topic 3 will replace it.

**Topic 2 (20:00–35:00).** Explain invulnerability. `hurt_timer` counts down by `dt`. `take_damage` returns immediately while the timer is above 0, and sets it to `0.6` seconds after a real hit. Example: two overlaps on consecutive frames produce one loss.

**Implement 2 (35:00–40:00).** Add the timer to `take_damage` and decrement it in `update`. Done when two quick calls from a debug key, spaced by tapping, still respect the timer. Holding the key for a second can deal a second hit after the timer ends.

**Topic 3 (40:00–45:00).** Explain a hazard overlap in world coordinates. The existing enemy rectangle is a valid hazard. Overlap calls `player.take_damage(1)`. The camera is irrelevant to the test because both rectangles are in world space.

**Implement 3 (45:00–50:00).** After the sprite update, if the rectangles overlap, damage the player. Done when walking into the enemy reduces health once, further overlap during the timer does nothing, and a later touch can hurt again. Print health or show it in the window title so the result is visible before the HUD exists.

**End state.** The player can be hurt by contact and is briefly safe afterward.

**Next review.** What `take_damage` refuses to do while `hurt_timer` is positive.

### Lesson 14 — The First Strike

**Review (0:00–5:00).** Ask how long invulnerability lasts and which rectangles are compared. Student shows the overlap test.

**Topic 1 (5:00–15:00).** Explain `KEYDOWN` for a swing. Held keys would start an attack on every frame. Example: Space sets `attack_timer = 0.2` only when it is already `0`.

**Implement 1 (15:00–20:00).** Handle `KEYDOWN` for `K_SPACE` in the event loop and call `player.start_attack()`. Done when one press sets the timer and holding Space does not restart it every frame. Decrement the timer by `dt` inside `update`.

**Topic 2 (20:00–35:00).** Explain a hitbox placed from `facing`. While `attack_timer > 0`, the hitbox is a rectangle one player-width wide, sitting against the player’s left or right side. Vertical facing can keep the last horizontal side, which matches Lesson 7. Draw the hitbox in a bright color using the camera offset so it appears in the right screen place. Build it in world coordinates.

**Implement 2 (35:00–40:00).** Add `attack_rect()` that returns the rectangle or `None`. Draw it when it exists. Done when a swing shows a short-lived box on the facing side and the box scrolls with the world.

**Topic 3 (40:00–45:00).** Explain one hit per swing. Give the enemy `health` and `take_damage`. A flag `attack_has_hit` resets when a swing starts. The first overlap damages the enemy and sets the flag.

**Implement 3 (45:00–50:00).** On Space’s swing, if the attack rect meets `enemy.rect` and the flag is clear, damage the enemy once. Done when a miss does nothing, a hit reduces enemy health by 1, and leaving the box overlapping for the whole swing does not drain the enemy.

**End state.** A melee attack with a visible hitbox and a single damage application.

**Next review.** Why Space is an event, where the hitbox sits, and what the flag prevents.

### Lesson 15 — Enemies That Fight Back

**Review (0:00–5:00).** Ask what `attack_has_hit` stores and when it resets. Student finds both sites.

**Topic 1 (5:00–15:00).** Explain an enemy as its own decision-maker. The patrol from Lesson 10 remains the far behavior. A new distance check chooses chase when the player is within 180 pixels. Use `Vector2` from enemy position to player position, `length()`, and `normalize()` for the chase step. Keep the per-axis wall response the player already uses. Copying the idea is the lesson. Sharing a helper can wait for Lesson 33, when the student has felt the duplication.

**Implement 1 (15:00–20:00).** Add `health` if Lesson 14 left it thin, and a mode name `"patrol"` or `"chase"`. Done when a print or the movement itself shows the mode flip at roughly 180 pixels. Remove prints before the meeting ends.

**Topic 2 (20:00–35:00).** Explain chase movement on both axes with the same wall revert the player uses. Speed stays below the player’s speed so a chase is escapable. The current enemy speed of 80 is a good chase speed. Patrol can stay slower or keep 80.

**Implement 2 (35:00–40:00).** In chase mode, step toward the player and resolve walls per axis. Done when the enemy follows around the inner wall by sliding, and returns to patrol when the player is far. Patrol limits still apply only in patrol mode.

**Topic 3 (40:00–45:00).** Explain contact damage as the Lesson 13 overlap, now that the enemy chooses to approach. Also drop the unused `color` parameter when the constructor is edited, and call `Enemy` with the arguments it really uses. `main.py` currently passes `SPEED` into the unused slot.

**Implement 3 (45:00–50:00).** Keep the overlap damage. Confirm a chase can cause a hit, invulnerability still blocks the next hit, and melee can still hurt the enemy. Done when all three are visible in one minute of play.

**End state.** One enemy patrols, chases, slides on walls, and deals contact damage.

**Next review.** Which mode uses patrol limits, and which mode uses the vector toward the player.

### Lesson 16 — Projectiles and Knockback

**Review (0:00–5:00).** Ask for the chase condition and the wall-resolution order inside chase.

**Topic 1 (5:00–15:00).** Explain a projectile as a sprite with a velocity and a remaining lifetime. Example: a small surface, a `Vector2` velocity, `lifetime` starting at `0.8`. `update` adds `velocity * dt` and subtracts `dt` from the lifetime. At 0 or below, `kill()` removes it from its group.

**Implement 1 (15:00–20:00).** Add `projectile.py` with that class and no collision yet. Done when a test instance created in the loop moves and disappears. It is fine to create that test instance once, then delete the test spawn when Topic 2 adds the real spawn.

**Topic 2 (20:00–35:00).** Explain a second group, `projectiles`. A key event spawns one projectile from the player center, velocity facing `facing * 300` on x. Draw this group with the same camera offset as the other sprites. Updating it needs `dt` only. A separate group avoids passing keyboard state into projectiles through the player’s update signature.

**Implement 2 (35:00–40:00).** On a chosen key (`F` or `LCTRL`), spawn into `projectiles`, update the group, and draw it with the offset. Done when a shot travels, scrolls correctly, and disappears.

**Topic 3 (40:00–45:00).** Explain impact. If a projectile rect meets the enemy, call `take_damage`, `kill` the projectile, and add a knockback vector once: a `Vector2` of length about 40 in the shot’s direction, applied to the enemy position, then resolved against walls so the push cannot end inside a tile.

**Implement 3 (45:00–50:00).** Implement that impact. Done when a shot that misses expires on its timer, a shot that hits deals one damage and a visible push, and melee still works.

**End state.** Milestone 4.

**Next review.** Why projectiles are their own group, and what `kill` changes.

**Gate for Phase 4.** Transfer task: make the melee hitbox taller than the player and show it still faces left and right. Demo invulnerability, one melee hit, and one projectile hit.

### Lesson 17 — Enemy Personalities, part 1

**Review (0:00–5:00).** Ask what removes a projectile, and what knockback is allowed to do to a wall.

**Topic 1 (5:00–15:00).** Explain a state name as the only input to movement. States for this enemy: `patrol`, `chase`, `retreat`. Retreat runs when health is at or below one third of max health. Example: a single `if` ladder that sets `self.state` before the move.

**Implement 1 (15:00–20:00).** Add `max_health` and the three state names. Done when damaging the enemy with melee can force `retreat` once health is low enough, even if retreat still moves like chase for a moment.

**Topic 2 (20:00–35:00).** Explain retreat as the chase vector multiplied by `-1`, at a slightly higher speed, still axis-resolved against walls. The enemy should not leave the world. The player clamp logic is the model.

**Implement 2 (35:00–40:00).** Implement retreat movement and a world clamp. Done when a wounded enemy moves away and slides on walls.

**Topic 3 (40:00–45:00).** Explain hysteresis so the state does not flicker at the boundary. Chase begins at 180 pixels. Patrol resumes only past 240. Retreat ignores distance until health recovers, and in this game health does not recover yet, so retreat lasts the rest of the fight. Say that plainly.

**Implement 3 (45:00–50:00).** Add the outer patrol radius. Done when the enemy does not twitch between patrol and chase at the boundary, and retreat still takes over at low health.

**End state.** One enemy with three states.

**Next review.** The two distance thresholds and the health rule for retreat.

### Lesson 17 continued — A second enemy

**Review (0:00–5:00).** Ask for the retreat rule and the two radii. Student shows the conditions.

**Topic 1 (5:00–15:00).** Explain a second personality as different data and a shorter state list, not a copy of the whole game loop. Example: a `Statue` or `Warden` that never patrols. It waits until the player is within 120 pixels, then chases. It has no retreat.

**Implement 1 (15:00–20:00).** Create the class in `enemy.py` or a new module, subclassing `Sprite`, reusing image loading. Done when the object can be constructed and drawn.

**Topic 2 (20:00–35:00).** Explain composition of groups. Both enemies belong in `all_sprites` for drawing and in an `enemies` group for damage and contact tests. A projectile checks the `enemies` group rather than one global name.

**Implement 2 (35:00–40:00).** Add `enemies` and point melee, projectiles, and contact damage at the group. Done when both enemies can be hit and both can hurt the player.

**Topic 3 (40:00–45:00).** Explain distinct numbers: the warden is slower and deals 2 damage. Numbers live as constructor arguments so Lesson 26 can gather them later.

**Implement 3 (45:00–50:00).** Spawn the warden in room B. Done when room A’s patrol enemy and room B’s warden behave differently, and a room transition does not leave the warden in the wrong room. The simplest rule: each room stores its enemy start positions and the transition places them.

**End state.** Two personalities, one damage path.

**Next review.** Why damage checks iterate a group.

### Lesson 18 — Treasure and Equipment

**Review (0:00–5:00).** Ask how many enemy objects a projectile can hit in one frame, and which group it walks.

**Topic 1 (5:00–15:00).** Explain an item as a dictionary: `name`, `kind`, `rect`, `image`. Example: the crystal asset at a floor cell in room A, kind `"relic"`.

**Implement 1 (15:00–20:00).** Load `crystal.jpeg`, scale it, and store one item dict. Draw it with the camera offset. Done when the crystal sits on the floor and scrolls with the room.

**Topic 2 (20:00–35:00).** Explain pickup. Overlap appends the dict to `player.inventory` and removes it from the room list. The world position is not useful in the inventory, so store the name and kind, or store the dict and set `rect` to `None`. Appending the same dict without removing it from the room would pick it up forever.

**Implement 2 (35:00–40:00).** Implement pickup. Done when walking over the crystal removes it and the inventory length becomes 1. A second overlap does not grow the list.

**Topic 3 (40:00–45:00).** Explain equipment as a dictionary of slots. Equipping the first relic sets `equipment["relic"]`. Draw the equipped name with `font.Font` at the top-left of the screen in screen coordinates, ahead of the full HUD lesson. One line is enough.

**Implement 3 (45:00–50:00).** Equip on pickup and draw the name. Done when the crystal name remains on screen after the sprite is gone, in both rooms.

**End state.** A collected, equipped relic, drawn as text.

**Next review.** What was removed from the room list, and what was stored on the player.

### Lesson 19 — Procedural Dungeons, part 1

**Review (0:00–5:00).** Ask what the inventory stores and what the room list no longer stores after a pickup.

**Topic 1 (5:00–15:00).** Explain `random.seed`. The same seed produces the same sequence. Example: seed `7`, then five `randrange` calls, run twice, same numbers. A run’s layout can be rebuilt from the seed stored later in the save file.

**Implement 1 (15:00–20:00).** Add `generate(seed)` on `World` that seeds and returns immediately after storing `self.seed`. Call it from a key (`G`) or from startup behind a flag the student can flip. Done when two calls with seed 7 print the same first number.

**Topic 2 (20:00–35:00).** Explain room rectangles on a tile grid. A room has a tile x, y, width, and height. Reject a room that overlaps an existing room or the map border. Example on paper: four rooms inside a 30×20 field of wall IDs.

**Implement 2 (35:00–40:00).** Fill a grid with wall IDs and place four non-overlapping room rectangles in a list. Done when a debug print shows four rooms whose tile rects do not overlap. No carving yet.

**Topic 3 (40:00–45:00).** Explain carving: for every tile inside a room rectangle, set the ID to floor. Leave a one-tile wall border on the whole map so the player cannot leave the generated area.

**Implement 3 (45:00–50:00).** Carve the rooms into the grid and `load_room` that grid. Done when `G` shows open rooms in a wall field. Corridors are the next meeting. The player should spawn on the first room’s floor.

**End state.** Seeded, separated rooms carved into a wall grid.

**Next review.** What the seed fixes, and which tiles carving changes.

### Lesson 19 continued — Corridors and a playable generated room

**Review (0:00–5:00).** Ask what seed 7 guarantees, and what carving writes into the grid.

**Topic 1 (5:00–15:00).** Explain an L-shaped corridor. From the center tile of room i to the center of room i+1, carve horizontally, then vertically, one tile wide. Connecting rooms in list order makes the floor connected without a separate graph search. Say that this is a construction guarantee, and a later course can teach a general connectivity check.

**Implement 1 (15:00–20:00).** Carve those corridors. Done when every room can be walked to from the first room. The student should walk it.

**Topic 2 (20:00–35:00).** Explain rebuilding collision from the generated IDs. `load_room` already rebuilds walls. Exits can be a single carved doorway on the outer border, or a tile in the last room marked `EXIT`. Use the last room so the goal is far from the spawn.

**Implement 2 (35:00–40:00).** Mark an exit and spawn the player in room 0. Done when the generated level blocks on walls and the exit tile is visible.

**Topic 3 (40:00–45:00).** Explain keeping the hand-built rooms. Generation is a mode, not a deletion. `load_room(room_a)` remains the way back. Store the seed on the world so the HUD can show it later.

**Implement 3 (45:00–50:00).** Bind a key that regenerates with a new seed and a key that reloads room A. Done when both paths work, and the enemy is placed on a generated floor tile rather than inside a carved wall.

**End state.** A seeded, connected dungeon that uses the same collision and exit rules as the hand-built rooms.

**Next review.** Why connecting room i to room i+1 reaches every room, and how the student gets back to room A.

### Lesson 20 — Finding the Player, part 1

**Review (0:00–5:00).** Ask how corridors are routed and what still owns wall rectangles after a generate.

**Topic 1 (5:00–15:00).** Explain tile coordinates. `tile_x = world_x // TILE_SIZE`. A walkable tile has ID `FLOOR`. Example: the player’s center converted to a tile, and a wall cell that must be rejected.

**Implement 1 (15:00–20:00).** Add `world_to_tile(pos)` and `is_walkable(tile_x, tile_y)` on `World`. Done when the player’s current tile prints as floor while they stand on floor and the function returns false on a wall. Remove the print after the check.

**Topic 2 (20:00–35:00).** Explain breadth-first search on a grid. A queue, a visited set, and four neighbors. The first time the search reaches the target, the path is the shortest in tile steps because every step costs the same. Work a 4×4 paper example before any code.

**Implement 2 (35:00–40:00).** Write `neighbors(tile)` returning in-bounds walkable tiles. Done when one floor tile prints four or fewer neighbors and a wall is absent from the list. This is the whole task. The search itself is the next meeting because a correct queue does not fit honestly into the remaining minutes after the paper example.

**Topic 3 (40:00–45:00).** Explain `came_from`: a dictionary from a tile to the tile that discovered it. Reconstructing a path is walking backward from the goal to the start, then reversing. Show the paper example’s dictionary.

**Implement 3 (45:00–50:00).** Add an empty `came_from` dictionary and a unit of code that records one discovery: when a neighbor is seen, store `came_from[neighbor] = current`. Done when a hand-started three-tile chain records two links. The full loop is Lesson 20 continued. Leaving a partial function that the student understands beats a pasted search they cannot read.

**End state.** Tile helpers and a clear model of `came_from`. The search loop is intentionally unfinished.

**Next review.** What a neighbor function must reject, and what a `came_from` entry means.

### Lesson 20 continued — Search and steering

**Review (0:00–5:00).** Ask what `came_from[neighbor] = current` records. Student uses the paper grid from last time.

**Topic 1 (5:00–15:00).** Explain the queue loop. Start from the enemy tile. Pop a tile, visit its neighbors, stop when the player tile is reached or the queue empties. Mark visited when enqueueing, so a cell is not queued twice.

**Implement 1 (15:00–20:00).** Implement `find_path(start, goal)` in a function that uses `neighbors` and returns the tile list or an empty list. Done when a path from a known floor tile to another prints a connected sequence. This function should not read the keyboard or the display.

**Topic 2 (20:00–35:00).** Explain reconstruction and a refresh timer. Recomputing every frame is needlessly busy and makes the enemy jitter. Recompute every `0.25` seconds, then aim at the next tile center in pixels.

**Implement 2 (35:00–40:00).** Reconstruct the path and store it on the enemy. Done when a debug draw, offset by the camera, shows the path for a quarter-second at a time. The debug draw can stay behind a `B` key.

**Topic 3 (40:00–45:00).** Explain steering. While a path exists, move toward the next tile center using the existing axis-separated collision. If the path is empty, fall back to direct chase so a bug in search does not freeze the enemy.

**Implement 3 (45:00–50:00).** Use the next waypoint for chase movement. Done when the enemy walks around the inner wall of room A instead of pressing into it, and still deals contact damage.

**End state.** Milestone 5, once Lessons 17–19 are also done: loot, a generated layout, and path following.

**Next review.** When the path refreshes, and what the enemy does if the search returns empty.

**Gate for Phase 5.** Same seed twice, different seed once, crystal in the inventory, enemy path visible around a wall.

### Lesson 21 — The Game HUD

**Review (0:00–5:00).** Ask how often the path refreshes and which coordinate space the waypoint uses.

**Topic 1 (5:00–15:00).** Explain `font.Font(None, 24)` and `render`. The HUD is drawn after the world, at screen coordinates such as `(16, 16)`. It ignores `camera_offset`. Example: a health string.

**Implement 1 (15:00–20:00).** Draw `Health {current}/{max}`. Done when the text stays pinned to the window while the dungeon scrolls.

**Topic 2 (20:00–35:00).** Explain a bar as two rectangles. The background is the maximum. The foreground width is `max(0, health / max_health) * bar_width`. Guard `max_health` of 0.

**Implement 2 (35:00–40:00).** Draw the player health bar under the text. Done when damage shortens the bar and it never extends past the background.

**Topic 3 (40:00–45:00).** Explain information order: player health, equipped relic name, current room or seed. Three lines, same font, stacked by font height.

**Implement 3 (45:00–50:00).** Draw those lines. Done when room transitions and generation update the text, and the relic line survives a room change.

**End state.** A readable HUD in screen space.

**Next review.** Why HUD positions ignore the camera, and how bar width is computed.

### Lesson 22 — Menus and Game States

**Review (0:00–5:00).** Ask which draw calls use the camera and which do not. Student points at world, sprites, and HUD.

**Topic 1 (5:00–15:00).** Explain a state string: `title`, `playing`, `paused`, `gameover`. The loop still polls events in every state. Update and gameplay drawing run in `playing`. Example: Enter on the title sets `playing`.

**Implement 1 (15:00–20:00).** Add `state = "title"` and a title draw. Done when the game opens on the title and Enter reaches the current room with the player movable.

**Topic 2 (20:00–35:00).** Explain pause. Escape toggles `playing` and `paused`. While paused, skip `update` for sprites and projectiles, keep drawing the last frame, and draw a pause label. Audio pause can wait for Lesson 23. The clock should still tick so `dt` does not become huge on the resume frame. Use the ticked `dt` only when `state == "playing"`.

**Implement 2 (35:00–40:00).** Implement Escape. Done when motion, attacks, and enemy movement stop under the pause label and resume on the next Escape.

**Topic 3 (40:00–45:00).** Explain game over. When player health reaches 0 during play, set `gameover`. `R` calls a `begin_run()` function that rebuilds the player, world room, enemies, and projectiles, then sets `playing` or `title`. Rebuilding is safer than trying to reset every attribute by hand.

**Implement 3 (45:00–50:00).** Detect health 0, show game over, and restart from `R`. Done when a death stops updates, and `R` starts a living player in room A.

**End state.** Title, play, pause, death, and restart.

**Next review.** Which updates run in each state, and what `begin_run` rebuilds.

### Lesson 23 — Sound of the Abyss

**Review (0:00–5:00).** Ask what still runs while paused, and what `begin_run` creates again.

**Topic 1 (5:00–15:00).** Explain `pygame.mixer.init`, `mixer.Sound`, and `Path`. Load in a function that returns the sound or `None` when the file is absent. Example: `lessons/assets/hurt.wav`. Playing `None` must be skipped so a missing file does not crash the run.

**Implement 1 (15:00–20:00).** Write `load_sound(path)` and load hurt, attack, and pickup. Done when missing files leave `None` and present files load after the display and mixer are initialized.

**Topic 2 (20:00–35:00).** Explain playing at the event, not every frame of a condition. Attack sound on `start_attack`. Hurt sound inside `take_damage` when the hit is accepted. Pickup sound when the inventory actually grows.

**Implement 2 (35:00–40:00).** Play those three sounds at those sites. Done when a rejected hit during invulnerability is silent, and a real hit is audible once.

**Topic 3 (40:00–45:00).** Explain `mixer.music` for a loop, `set_volume`, and pausing music when the game state is `paused`. Volume is a float the save file will later store.

**Implement 3 (45:00–50:00).** Start music on entering `playing`, pause and unpause with the menu state, and store `volume` in a name used by `set_volume`. Done when pause silences or pauses music and resume continues it.

**End state.** Event-driven sound and a music loop with a volume value.

**Next review.** Why the hurt sound lives inside the successful branch of `take_damage`.

### Lesson 24 — Impact and Atmosphere

**Review (0:00–5:00).** Ask which branch plays the hurt sound, and what pause does to music.

**Topic 1 (5:00–15:00).** Explain a particle as a dictionary: position, velocity, remaining life, color. Spawn a handful when damage is dealt. Update them only while playing. Drop them when life reaches 0.

**Implement 1 (15:00–20:00).** Add a list and spawn 8 particles at the enemy center on a melee hit. Done when they appear, drift, and vanish. Draw them with the camera offset.

**Topic 2 (20:00–35:00).** Explain a damage number: text, world position, velocity upward, life. Draw with the camera offset plus the font surface. This is different from the HUD, which is screen space.

**Implement 2 (35:00–40:00).** Spawn a number on player hurt and on enemy hurt. Done when the number rises and disappears, and it stays attached to the world while the camera moves.

**Topic 3 (40:00–45:00).** Explain screen shake as an extra offset added only while drawing, decaying by `dt`. It must not be written into `player.position` or into the stored camera clamp. A `shake_timer` set to `0.15` on player hurt is enough. The draw offset is a random vector inside a few pixels while the timer is positive.

**Implement 3 (45:00–50:00).** Add shake on player damage. Done when a hit jolts the view and the player’s world position is unchanged afterward. Collision still matches the walls.

**End state.** Milestone 6.

**Next review.** Which offsets affect simulation, and which exist only for drawing.

**Gate for Phase 6.** Start at the title, pause, take a hit with sound, number, particles, and shake, die, restart.

### Lesson 25 — The Abyssal Guardian, part 1

**Review (0:00–5:00).** Ask which offset shake is allowed to change. Student points at the draw-only value.

**Topic 1 (5:00–15:00).** Explain a boss as an enemy with a phase and a pattern timer. Phase 1 runs while health is above half. The first pattern is a wind-up then a dash: `0.6` seconds of standing still, then `0.3` seconds of high speed toward the player’s position sampled at the start of the dash.

**Implement 1 (15:00–20:00).** Create `Boss` with health, phase, and a pattern timer. Spawn it in the last generated room or in room B, and keep the ordinary enemies out of that arena. Done when the boss is visible and can already take melee damage.

**Topic 2 (20:00–35:00).** Explain locking the sampled direction. If the boss aims every frame during the dash, the attack becomes a chase. Store `dash_vector` when the wind-up ends.

**Implement 2 (35:00–40:00).** Implement wind-up and dash with axis-separated wall collision. Done when the boss commits to a direction and can miss.

**Topic 3 (40:00–45:00).** Explain boss contact damage using the player’s existing invulnerability. A dash that overlaps the player calls `take_damage(2)`.

**Implement 3 (45:00–50:00).** Add that damage. Done when a missed dash is safe and a hit takes 2 health with invulnerability afterward.

**End state.** A boss with one committed dash attack.

**Next review.** When `dash_vector` is captured, and why it is not updated during the dash.

### Lesson 25 continued — Second attack and arena

**Review (0:00–5:00).** Ask when the dash direction is sampled. Student shows the assignment.

**Topic 1 (5:00–15:00).** Explain a second pattern: a aimed projectile using the Lesson 16 class, fired at the end of a `0.8` second wind-up. The boss alternates dash, shot, dash, shot.

**Implement 1 (15:00–20:00).** Add the shot pattern and alternate. Done when both attacks are visible and the projectile can hurt the player once.

**Topic 2 (20:00–35:00).** Explain phase 2 at or below half health. The pattern timer thresholds drop (faster wind-ups). The state change happens in one place so both attacks speed up together.

**Implement 2 (35:00–40:00).** Switch phase from health. Done when crossing half health visibly speeds the next cycle. Show health with the HUD.

**Topic 3 (40:00–45:00).** Explain an arena lock. While the boss is alive, the exit overlap does not load the next room. After `health` reaches 0, `kill()` the boss and allow the exit. This is a rule in the transition check, not a wall.

**Implement 3 (45:00–50:00).** Guard the transition with the boss group. Done when the doorway is ignored during the fight and works after the boss is defeated.

**End state.** Two attacks, a phase change, and a locked arena.

**Next review.** What disables the exit, and what restores it.

### Lesson 26 — Balance and Replayability

**Review (0:00–5:00).** Ask what locks the arena and what the two boss patterns are.

**Topic 1 (5:00–15:00).** Explain numbers as data. A dictionary `BALANCE` holds player health, enemy health, speeds, contact damage, and boss timings. Methods read the dictionary. Example: one key `boss_dash_speed`.

**Implement 1 (15:00–20:00).** Create the dictionary in a `balance.py` module and replace three literals the student chooses. Done when changing one value and restarting changes play without any other edit.

**Topic 2 (20:00–35:00).** Explain a pass over one encounter. The student plays the arena, writes down one number that feels wrong, and changes that entry. The teaching point is the loop: observe, change data, restart, observe.

**Implement 2 (35:00–40:00).** Change one boss or enemy value based on a play note. Done when the student can say what they changed and what they felt.

**Topic 3 (40:00–45:00).** Explain a weighted loot list: pairs of item name and weight. A total-weight roll picks one. The crystal remains one entry. A second entry might be a small heal.

**Implement 3 (45:00–50:00).** Add `choose_loot(rng)` and use it when a chest or a defeated boss spawns a reward. Done when several defeats with different seeds can show more than one item kind, and a fixed seed repeats the pick.

**End state.** Combat numbers live in data. Loot has weights.

**Next review.** Which file a designer edits to change boss speed, and how a weight is used.

### Lesson 27 — Save Your Progress

**Review (0:00–5:00).** Ask where boss speed lives now, and what a weight changes.

**Topic 1 (5:00–15:00).** Explain `json.dump` of a dictionary: `volume`, `seed` of the last generated run if you want it, and `boss_defeated` as a progress flag. Runs themselves reset. Settings and that flag persist. Example file `save.json` beside `main.py`.

**Implement 1 (15:00–20:00).** Add `save_progress(data, path)` that writes the dictionary. Done when quitting with `K` or window close writes a file the student can open and read.

**Topic 2 (20:00–35:00).** Explain load failures. Missing file and invalid JSON both return defaults: volume `0.6`, `boss_defeated` false. A present file with the wrong types also falls back for that key. Show `try` / `except` for `FileNotFoundError` and `json.JSONDecodeError`.

**Implement 2 (35:00–40:00).** Implement `load_progress`. Done when deleting the file still starts the game, and replacing the file with `{` still starts the game on defaults.

**Topic 3 (40:00–45:00).** Explain applying the data. Set music volume from the loaded value. If `boss_defeated` is true, the title can say the abyss has been escaped once. Changing volume in pause and then saving is enough persistence for this lesson.

**Implement 3 (45:00–50:00).** Load on startup and save on quit and on victory-flag changes. Done when a restarted process keeps the volume the student set.

**End state.** A validated save for settings and one progress flag.

**Next review.** Which errors fall back to defaults, and which values are saved on purpose.

### Lesson 28 — Escape the Abyss

**Review (0:00–5:00).** Ask what `load_progress` returns when the file is missing. Student shows the defaults.

**Topic 1 (5:00–15:00).** Explain the win rule: the boss is defeated and the player overlaps the arena exit. That sets state `victory` and `boss_defeated` true, then saves.

**Implement 1 (15:00–20:00).** Add the victory condition beside the existing transition rule. Done when defeating the boss and taking the exit reaches `victory` rather than a quiet room swap. If the exit previously changed rooms, victory replaces that swap only for the arena exit.

**Topic 2 (20:00–35:00).** Explain the victory screen: a short line of text, the relic name, and the instruction to press `R`. It reuses the state drawing from Lesson 22. Updates stay stopped.

**Implement 2 (35:00–40:00).** Draw the victory state. Done when the screen holds still on the win text.

**Topic 3 (40:00–45:00).** Explain restart versus persist. `R` calls `begin_run()`, which resets health, rooms, enemies, and the boss, and leaves volume and the saved `boss_defeated` flag alone. The flag records that a win has happened. It does not skip the fight on the next run.

**Implement 3 (45:00–50:00).** Wire `R` on victory and on game over to `begin_run`. Done when a win, a loss, and a restart all work, and the saved volume survives.

**End state.** Milestone 7: a full run lifecycle.

**Next review.** The exact win condition, and which data restart clears.

**Gate for Phase 7.** Demo win, loss, restart, and a reloaded volume. Explain one balance value and one save default.

### Lesson 29 — Finding Hidden Bugs

**Review (0:00–5:00).** Ask for the win condition from memory. Student then demonstrates it.

**Topic 1 (5:00–15:00).** Explain a bug report as steps, expected result, and actual result. The instructor plants one bug before class, for example subtracting the camera offset inside collision, or forgetting to rebuild `walls` after `load_room`. The student does not get the cause.

**Implement 1 (15:00–20:00).** The student writes the three-part report after reproducing the symptom. Done when another person could follow the steps. No fix yet.

**Topic 2 (20:00–35:00).** Explain a hypothesis and a log. Add a print or a short log line at one boundary the hypothesis names. The student predicts the line’s output before running.

**Implement 2 (35:00–40:00).** Add one log, run, and compare with the prediction. Done when the student can say whether the hypothesis survived. Remove the log before the meeting ends if the bug is fixed in Topic 3. If the fix needs more time, the log stays and Lesson 30’s review starts from it.

**Topic 3 (40:00–45:00).** Explain an assertion as a condition that must be true: after `take_damage`, health is at least 0; a loaded room’s wall list matches the current map. An assertion that fires has located a broken invariant.

**Implement 3 (45:00–50:00).** Fix the planted bug and add one assertion that would have failed while the bug was present. Done when the game behaves again and the student can explain the hypothesis that worked.

**End state.** One bug fixed with a written repro and a checked assumption.

**Next review.** The repro steps, and the assertion that guards the fix.

### Lesson 30 — Automated Testing

**Review (0:00–5:00).** Ask for the planted bug’s symptom and the assertion that now guards it.

**Topic 1 (5:00–15:00).** Explain a pure function: inputs in, value out, no display. `apply_damage(health, amount, hurt_timer, dt_ready)` can return the new health and timer. `Player.take_damage` calls it. The window is not required.

**Implement 1 (15:00–20:00).** Extract the damage rule into a function in a module that does not import the display setup at import time. Done when the game still applies invulnerability and the function can be called from a small `python -c` check.

**Topic 2 (20:00–35:00).** Explain `unittest`. Three cases: ordinary damage, damage that would pass below 0, and a positive hurt timer that rejects the hit. Example file `test_rules.py`.

**Implement 2 (35:00–40:00).** Write those three tests and run `python -m unittest`. Done when they pass.

**Topic 3 (40:00–45:00).** Explain a save round trip without the game loop. Call `save_progress` and `load_progress` on a temporary path. A second test adds one item dict to a list through the pickup function if that function was extracted, or tests `choose_loot` with a seeded generator.

**Implement 3 (45:00–50:00).** Add the save round-trip test and one loot or inventory test. Done when `unittest` runs the new tests with the game closed.

**End state.** Damage, save/load, and loot or inventory covered by tests.

**Next review.** Which functions the tests call, and why they do not open a window.

### Lesson 31 — Performance and Display Options

**Review (0:00–5:00).** Ask what `apply_damage` returns, and how the student runs the tests.

**Topic 1 (5:00–15:00).** Explain `clock.get_fps()` as a reading, drawn on the HUD. It tells the student whether a later change made the frame rate fall. It is a measurement, not a fix.

**Implement 1 (15:00–20:00).** Draw FPS with the other HUD text. Done when the number stays in screen space and updates during play.

**Topic 2 (20:00–35:00).** Explain fullscreen as another `set_mode` call. Keep the logical size the camera uses, or scale a fixed 600×400 surface onto the display. The second option is the one that preserves the Lesson 11 camera math. Blit the game onto a `SCREEN_WIDTH` by `SCREEN_HEIGHT` surface, then scale that surface to the window.

**Implement 2 (35:00–40:00).** Add `F11` to toggle fullscreen while drawing through the fixed logical surface. Done when the camera clamp still uses 600×400 and the picture fills the display.

**Topic 3 (40:00–45:00).** Explain cleanup. Projectiles already expire. Particles need a cap: if the list exceeds 80, drop the oldest. This is the measured fix if particle bursts from the boss lower the FPS reading. If they do not, the cap is still the right guard, and the student records the FPS before and after a boss pattern.

**Implement 3 (45:00–50:00).** Cap the particle list and record the two FPS observations in the progress log. Done when a long fight does not grow the list without bound.

**End state.** A fullscreen toggle, an FPS reading, and a bounded particle list.

**Next review.** What size the camera believes the screen is, versus the display mode.

### Lesson 32 — Accessibility and Final Polish

**Review (0:00–5:00).** Ask what the camera’s logical size is during fullscreen. Student shows the constant.

**Topic 1 (5:00–15:00).** Explain a HUD scale of 1 or 2. Font size and bar width multiply by the scale. The gameplay surface stays the same.

**Implement 1 (15:00–20:00).** Add `hud_scale` and use it in the HUD. Done when a key in the pause menu, or `H`, switches between the two sizes.

**Topic 2 (20:00–35:00).** Explain a control dictionary: `"left": pygame.K_LEFT` and the other movement actions. `update` reads the dictionary. Remapping changes data. The pause screen can cycle left between Left and `A`, and the other directions similarly, one action per key press of `[` and `]`.

**Implement 2 (35:00–40:00).** Move the four movement checks to the dictionary and add one remap control. Done when the player can move with the remapped key and the old key is left unused for that action.

**Topic 3 (40:00–45:00).** Explain reduce-motion. A flag skips the shake offset. Volume from Lesson 23 is already a setting. Both belong in the pause screen as on/off lines.

**Implement 3 (45:00–50:00).** Add the flag and a pause-screen toggle. Done when a hit with the flag on produces particles and damage and leaves the camera steady. Save the flag in `save.json` if the save functions already exist.

**End state.** Milestone 8.

**Next review.** Which settings change data, and which function reads the movement keys.

**Gate for Phase 8.** Tests pass. Fullscreen works. Reduce-motion cancels shake. The student writes repro steps for a bug the instructor names only by symptom.

### Lesson 33 — Clean Up the Codebase

**Review (0:00–5:00).** Ask where movement keys are stored and what reduce-motion skips.

**Topic 1 (5:00–15:00).** Explain responsibilities out loud: `main.py` runs states and the frame, `player.py` is the adventurer, `world.py` is maps and tile collision data, `enemy.py` is enemy decisions, `balance.py` is numbers, save functions own the file. The student says what each file is allowed to call.

**Implement 1 (15:00–20:00).** Write that responsibility list into the progress log in the student’s words. Done when every current module appears once.

**Topic 2 (20:00–35:00).** Explain one extraction that removes real duplication. Player and enemy both resolve an axis against walls. A function `move_and_collide(position, rect, delta, walls, axis)` is the shared rule. Behavior must stay identical.

**Implement 2 (35:00–40:00).** Extract that helper and use it from both classes. Done when sliding, chase, and knockback still work. Run the unittest module too.

**Topic 3 (40:00–45:00).** Explain the camera block in `main.py` as a function `camera_offset_for(player_rect, world_size, screen_size)`. Pure: rectangles and sizes in, vector out.

**Implement 3 (45:00–50:00).** Move the clamp math into that function. Done when the view still follows and still stops at the edges. Add one unittest for the clamp at a world corner if time remains inside the five minutes. If it does not, the test is the first implementation task’s neighbor and goes into the progress log as optional follow-up for Lesson 34’s review, not as extra time today.

**End state.** One shared collision helper, one pure camera function, and a spoken architecture.

**Next review.** What the helper changed for callers, and what stayed the same on screen.

### Lesson 34 — Package the Game

**Review (0:00–5:00).** Ask what `camera_offset_for` receives and returns. Student runs the corner case mentally: player at `(0, 0)`, offset stays `(0, 0)`.

**Topic 1 (5:00–15:00).** Explain a dependency list. `requirements.txt` contains the Pygame version the student actually imports. They can read it from `pygame.__version__`.

**Implement 1 (15:00–20:00).** Write `requirements.txt` with that pin. Done when the file is in the project root and names Pygame.

**Topic 2 (20:00–35:00).** Explain asset paths that start from `__file__`. A packaged copy still works if every load goes through those paths. A relative string `"lessons/assets/adventurer.jpeg"` depends on the shell directory and is the failure to look for.

**Implement 2 (35:00–40:00).** Search the modules for image and sound loads and make each one use `Path(__file__)`. Done when a launch from a different current directory still shows the adventurer and still loads sounds.

**Topic 3 (40:00–45:00).** Explain a clean-copy check. Copy the project folder to a temporary directory, excluding `__pycache__`, and run `python main.py` there. That is the packaging test for this course. A platform-specific frozen executable is optional follow-up, not the five-minute task.

**Implement 3 (45:00–50:00).** Perform the copy and the launch. Done when the title screen appears from the copy. Record any missing file in the progress log and fix the path before calling the milestone done.

**End state.** A pinned dependency and a copy that starts.

**Next review.** The command and the folder the student used for the clean run.

### Lesson 35 — The Portfolio Release

**Review (0:00–5:00).** Ask where assets are anchored and what `requirements.txt` is for.

**Topic 1 (5:00–15:00).** Explain a README a stranger can use: what the game is, how to install the requirement, the command to run, and the controls. The controls must match the remap defaults.

**Implement 1 (15:00–20:00).** Write those sections in `README.md` at the project root. Done when the instructor can follow the run steps without asking a question.

**Topic 2 (20:00–35:00).** Explain evidence: three screenshots, or three described capture moments if screenshots are taken outside the five-minute block. Moments: the title, a fight with the HUD, the victory screen. Store them under a `docs/` or `lessons/` path the README links to.

**Implement 2 (35:00–40:00).** Capture or place the three images and link them. Done when the README shows the three moments. If capture software is slow, the student writes the three filenames and takes the images immediately after the meeting. The links must resolve before the phase gate.

**Topic 3 (40:00–45:00).** Explain credits and a license. Credit the adventurer, enemy, and crystal sources as the student actually obtained them. Choose a license and put its name in the README. If a source forbids redistribution, say so and keep that file out of a public release.

**Implement 3 (45:00–50:00).** Add the credits and the license line. Done when every asset in `lessons/assets` is mentioned.

**End state.** A documented game with controls, credits, and pictures.

**Next review.** Read the controls section against the keys in the code.

### Lesson 36 — Independent Developer Challenge

This meeting keeps the clock. The three blocks are the student’s feature, not three new syllabus topics. Agree the feature at the end of Lesson 35 so the student arrives with a sentence: what the player can do, which files may change, and what “done” looks like on screen. Good fits: a trap tile, a third enemy that only retreats, or a relic that raises max health. The instructor rejects a feature that needs a new engine, a new room system, or more files than the student can name.

**Review (0:00–5:00).** The student reads their one-sentence feature and the done condition. The instructor asks which existing function they will call. That is the whole review.

**Topic 1 (5:00–15:00).** The student explains the plan: data they will add, the method that will change, and the draw or collision path involved. The instructor asks one edge question (what happens in the other room, on pause, or at health 0). The student adjusts the plan verbally.

**Implement 1 (15:00–20:00).** The student writes the data and the empty method or the new dictionary keys only. Done when the game still runs and the new names exist.

**Topic 2 (20:00–35:00).** The instructor teaches only the API the student is missing, if they hit one. If they are not stuck, this block is silent work and the instructor watches. The 15 minutes belong to the attempt.

**Implement 2 (35:00–40:00).** Continue the attempt. Done when the feature works on the main path or the student has a written hypothesis about the failing case.

**Topic 3 (40:00–45:00).** The student explains the code they wrote, function by function, and names one case they have not handled.

**Implement 3 (45:00–50:00).** They handle that case or record it as a known limit in the README. Done when they demonstrate the feature and state the limit aloud.

**End state.** Final milestone. A portfolio build plus a feature the student can explain.

**Next review.** There is no next syllabus lesson. The progress log’s last row is the feature sentence, the demo result, and the known limit.

**Gate for Phase 9.** A clean copy still runs. The README matches the keys. The independent feature is demonstrated and explained without the instructor driving the keyboard.

## Worked example of one topic’s workflow

Use Lesson 12, Topic 1, as the pattern for every other topic.

1. Tell the student an exit is how the adventurer leaves a room.
2. On the board, draw one row of IDs and mark a single `2`.
3. Open `world.py` and point at the wall loop. Say the exit uses that loop and a different list.
4. Task: ID `2`, a surface, `self.exits`, and the right-edge cell on row 6. Done when the player can stand on that cell.
5. The student edits. The instructor does not open the Lesson 11 reference or type the loop.
6. If they stall, hint: “walls undo movement; this list must not.” Then: “the loop that appends `Rect`s.” Then: “skip `WALL` for this append.”
7. Read their loop. Ask why `2` is absent from `self.walls`.
8. Run the game. Walk into the doorway and into a normal wall.
9. Ask them to explain the loop from memory.
10. Log the hint level. The next review asks the walls-versus-exits question before any file is opened.

## Schedule index

| Meeting | Title | Phase |
|---|---|---|
| 1 | Enter the Abyss | 1 |
| 2 | The First Movement | 1 |
| 3 | Eight Directions | 1 |
| 4 | The First Walls | 1 |
| 5 | The Adventurer | 2 |
| 6 | Pixel Art Awakens | 2 |
| 7 | Animation states | 2 |
| 7 continued | Facing | 2 |
| 8 | Modules, sprites, Git | 2 |
| 9 | Dungeon tiles | 3 |
| 10 | Collision and the patrolling enemy | 3 |
| 11 | Camera | 3 |
| 12 | Rooms and exits | 3 |
| 13 | Health and damage | 4 |
| 14 | Melee | 4 |
| 15 | Enemy chase and contact | 4 |
| 16 | Projectiles and knockback | 4 |
| 17 | Enemy states | 5 |
| 17 continued | Second enemy | 5 |
| 18 | Treasure and equipment | 5 |
| 19 | Seeded rooms | 5 |
| 19 continued | Corridors | 5 |
| 20 | Tile search foundations | 5 |
| 20 continued | Path following | 5 |
| 21 | HUD | 6 |
| 22 | Menus and states | 6 |
| 23 | Audio | 6 |
| 24 | Particles, numbers, shake | 6 |
| 25 | Boss dash | 7 |
| 25 continued | Boss shot, phase, arena | 7 |
| 26 | Balance data and loot weights | 7 |
| 27 | Save and load | 7 |
| 28 | Victory and restart | 7 |
| 29 | Debugging practice | 8 |
| 30 | Unit tests | 8 |
| 31 | FPS, fullscreen, cleanup | 8 |
| 32 | HUD scale, remap, reduce-motion | 8 |
| 33 | Refactor collision and camera | 9 |
| 34 | Requirements and clean copy | 9 |
| 35 | README, captures, credits | 9 |
| 36 | Independent feature | 9 |

Forty-one meetings. Thirty-six syllabus lessons, plus five continuations where a five-minute implementation block could not hold the work: animation facing, the second enemy, corridors, the search loop after `came_from` is understood, and the boss’s second phase. The index lists those as the “continued” rows.

For the cohort whose modules already contain Lessons 1–6, 8, 9, and 10 plus the early enemy: teach Lesson 11 next, then Lesson 12, then the Lesson 7 pair before Lesson 14, then Lesson 13 onward. Use the phase gates anyway. A student who cannot explain world coordinates does not start room transitions.
