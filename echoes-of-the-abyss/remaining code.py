"""TEACHING GUIDE: Remaining Code for Echoes of the Abyss

This is a lesson script and code-placement guide, not a runnable game module.
Each lesson is designed as a short read-aloud discussion followed by a small
implementation attempt. The student should reason, inspect the current files,
and write a few lines during the implementation period; these are not five
minutes of uninterrupted typing.

The sequence builds a compact first release around this example hook:
an Echo Pulse briefly reveals hidden objects and stuns nearby enemies. Confirm
or change that design before teaching. The snippets are intentionally small;
they show the next change, not every line of a finished commercial game.
"""

# LESSON 1 OF 20 - Set up a clean Python project
# READ ALOUD (about 5 minutes):
# Before adding gameplay, let's make sure the project can be installed and
# launched consistently. Pygame is an external package, so the project needs
# to state that dependency instead of relying on whichever packages happen
# to be installed on one computer. Python also creates cache files when it
# runs modules. Those files are useful locally but are not game source and
# should not become part of a release. We will record the runtime dependency
# and tell Git which generated folders to ignore. These are plain text project
# files, not Pygame features. We should choose and verify the exact Pygame
# version before shipping, but first we can declare the package we use.
#
# TOOLS: pip, requirements files, Git ignore patterns.
# IMPLEMENT (about 5 minutes): add the dependency and generated-file patterns.
# DESTINATION: requirements.txt and .gitignore, both at project root.
REQUIREMENTS_TXT = "pygame"
GITIGNORE = "__pycache__/\n*.py[cod]\n.venv/\nbuild/\ndist/\n"

# LESSON 2 OF 20 - Put tunable values in one place
# READ ALOUD:
# Game values change while we tune movement and combat. If a speed is copied
# into several files, changing it safely means finding every copy. A settings
# module gives shared values one clear home. Python imports let another module
# use those names. Constants are conventionally written in uppercase to show
# that they are configuration, not temporary state. We will start with screen
# size, frame rate, player health, and the few values used by the first combat
# prototype. We should not try to balance them from imagination; these are
# starting values that playtesting will change.
#
# TOOLS: Python modules, imports, named constants.
# IMPLEMENT: create the file and move only a few literal values into it.
# DESTINATION: settings.py (new file).
SETTINGS_SNIPPET = r'''
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Echoes of the Abyss"
PLAYER_SPEED = 210
PLAYER_MAX_HEALTH = 5
PLAYER_INVULNERABLE_SECONDS = 0.8
PLAYER_ATTACK_COOLDOWN = 0.35
PLAYER_ATTACK_DAMAGE = 1
ECHO_COOLDOWN = 5.0
ECHO_RADIUS = 150
'''

# LESSON 3 OF 20 - Make the game safe to import
# READ ALOUD:
# At the moment main.py initializes Pygame and starts its loop as soon as
# Python reads the file. That makes it hard for another module to import a
# helper from main.py, because importing would unexpectedly open a window.
# Put startup and the loop inside main(). Python's __name__ variable tells us
# whether this file was launched directly or imported by another module. The
# standard main guard lets direct launch keep working while imports stay safe.
# We are not changing the game loop's behavior yet; this is a small structural
# change that gives future features a predictable entry point.
#
# TOOLS: functions, indentation, __name__ guard.
# IMPLEMENT: wrap existing startup/loop/quit code in main and add the guard.
# DESTINATION: main.py, around current top-level initialization and loop.
MAIN_GUARD_SNIPPET = r'''
def main():
    pygame.init()
    # Existing display setup and game loop go here.
    pygame.quit()

if __name__ == "__main__":
    main()
'''

# LESSON 4 OF 20 - Separate world coordinates from the camera
# READ ALOUD:
# The map and the window currently have the same size, so the whole level is
# visible at once. A camera lets a larger world move underneath a smaller
# window. The Player and wall rectangles stay in world coordinates; only their
# drawing positions shift. pygame.Vector2 stores the camera's x and y offset.
# The camera follows the Player's center, then clamps to the edges so it never
# shows empty space beyond the map. Rect.move gives us a shifted copy for
# drawing without changing the rectangle used by collision. This lesson adds
# the camera calculation; the next lesson will use it in the drawing code.
#
# TOOLS: pygame.Vector2, Rect.center, Rect.move, max/min clamping.
# IMPLEMENT: create a Camera and calculate a clamped offset.
# DESTINATION: camera.py (new file).
CAMERA_FOLLOW_SNIPPET = r'''
class Camera:
    def __init__(self):
        self.offset = pygame.Vector2()

    def follow(self, target, world_size, screen_size):
        self.offset.x = target.centerx - screen_size[0] / 2
        self.offset.y = target.centery - screen_size[1] / 2
        self.offset.x = max(0, min(world_size[0] - screen_size[0], self.offset.x))
        self.offset.y = max(0, min(world_size[1] - screen_size[1], self.offset.y))

    def to_screen(self, rect):
        return rect.move(-round(self.offset.x), -round(self.offset.y))
'''

# LESSON 5 OF 20 - Draw the world through the camera
# READ ALOUD:
# The camera offset is useful only if every world object is drawn relative to
# it. For each tile, subtract the offset from the tile's world position before
# blitting it. For each sprite, use the camera's to_screen method to make a
# temporary screen rectangle. Do not subtract the offset from self.rect or
# wall rectangles. Those still represent real world positions and are needed
# for collision. Pygame clips pixels outside the display automatically, so
# tiles outside the window do not need special removal. The map's pixel size
# should come from its row and column counts multiplied by tile size.
#
# TOOLS: Surface.blit, Rect, coordinate subtraction, list length.
# IMPLEMENT: calculate dimensions and offset tile positions during drawing.
# DESTINATION: world.py; draw(screen, camera_offset) and World.__init__.
WORLD_CAMERA_SNIPPET = r'''
self.width = len(self.tile_map[0]) * self.TILE_SIZE
self.height = len(self.tile_map) * self.TILE_SIZE

def draw(self, screen, camera_offset):
    for row_index, row in enumerate(self.tile_map):
        for column, tile_id in enumerate(row):
            image = self.tile_images[tile_id]
            x = column * self.TILE_SIZE - round(camera_offset.x)
            y = row_index * self.TILE_SIZE - round(camera_offset.y)
            screen.blit(image, (x, y))
'''

# LESSON 6 OF 20 - Give the Player health
# READ ALOUD:
# Health is state: it describes the Player now and changes when the game
# happens. Keep it on the Player object beside movement state. Damage should
# never reduce health below zero, and healing should never pass the maximum.
# A short invulnerability timer prevents one overlap from draining all health
# over several frames. Delta time is measured in seconds, so subtracting dt
# makes the timer behave similarly at different frame rates. A Boolean return
# value from take_damage lets the game know whether damage was actually applied
# and whether to play a sound or show an effect.
#
# TOOLS: instance attributes, max/min, delta time, return values.
# IMPLEMENT: initialize health and add one damage and one healing method.
# DESTINATION: player.py, inside Player.__init__ and Player class.
PLAYER_HEALTH_SNIPPET = r'''
self.max_health = PLAYER_MAX_HEALTH
self.health = self.max_health
self.invulnerable_time = 0.0
self.dead = False

def take_damage(self, amount):
    if self.dead or self.invulnerable_time > 0:
        return False

    self.health = max(0, self.health - amount)

    self.invulnerable_time = PLAYER_INVULNERABLE_SECONDS

    self.dead = self.health == 0

    return True

def heal(self, amount):
    self.health = min(self.max_health, self.health + amount)
'''

# LESSON 7 OF 20 - Add a cooldown-based melee attack
# READ ALOUD:
# An attack needs a clear reach, direction, damage amount, and time before it
# can happen again. We will use the last nonzero movement direction as facing.
# A Rect is a simple hitbox that can be checked against enemy rectangles with
# colliderect. The hitbox should be placed just in front of the Player. The
# attack method returns the hitbox once when the cooldown permits; returning
# None means no attack started. This keeps attack timing separate from the
# main loop. We will add hit effects and animation after the rule works.
#
# TOOLS: pygame.Rect, Vector2, colliderect, cooldown timers.
# IMPLEMENT: add facing, cooldown state, and a small attack method.
# DESTINATION: player.py, inside Player; update facing from movement input.
PLAYER_ATTACK_SNIPPET = r'''
self.facing = pygame.Vector2(1, 0)
self.attack_cooldown = 0.0

def attack(self):
    if self.dead or self.attack_cooldown > 0:
        return None
    self.attack_cooldown = PLAYER_ATTACK_COOLDOWN
    hitbox = pygame.Rect(0, 0, 48, 48)
    hitbox.center = self.rect.center + self.facing * 38
    return hitbox
'''

# LESSON 8 OF 20 - Give an enemy health and a readable response
# READ ALOUD:
# The Player's attack can now produce a rectangle. Enemies need a health value
# and a method that receives damage. When health reaches zero, Sprite.kill()
# removes that enemy from every Pygame group it belongs to. This avoids keeping
# defeated enemies in update and draw loops. The existing patrol enemy can
# remain simple for now. A later enemy can pursue the Player, but it should
# still receive the Player and walls as arguments instead of reading globals.
#
# TOOLS: Sprite groups, instance state, Rect.colliderect, Sprite.kill.
# IMPLEMENT: add health and take_damage; apply the Player hitbox to enemies.
# DESTINATION: enemy.py for enemy state; main.py attack event for hit checks.
ENEMY_DAMAGE_SNIPPET = r'''
self.health = 3
self.stun_time = 0.0

def take_damage(self, amount):
    self.health = max(0, self.health - amount)
    if self.health == 0:
        self.kill()
        return True
    return False

# In main.py, after player.attack() returns a hitbox:
for enemy in enemies:
    if hitbox and hitbox.colliderect(enemy.rect):
        enemy.take_damage(PLAYER_ATTACK_DAMAGE)
'''

# LESSON 9 OF 20 - Make enemy contact damage the Player
# READ ALOUD:
# Collision can trigger a game rule. If an enemy touches the Player, the
# Player may take damage. The health method already protects against repeated
# hits during invulnerability. Keep movement and contact checks in the update
# phase, after both objects have updated. This gives us a predictable order:
# move, check overlap, apply damage, then draw. Later we can replace constant
# contact damage with wind-up attacks, so players can see danger and react.
# For this first pass, one overlap should apply at most one damage event until
# the invulnerability timer expires.
#
# TOOLS: Rect.colliderect, update order, timer state.
# IMPLEMENT: add the contact check and decrement timers once per frame.
# DESTINATION: main.py game update block and player.py timer update.
CONTACT_DAMAGE_SNIPPET = r'''
self.invulnerable_time = max(0, self.invulnerable_time - dt)
self.attack_cooldown = max(0, self.attack_cooldown - dt)

if enemy.rect.colliderect(player.rect):
    player.take_damage(ENEMY_CONTACT_DAMAGE)
'''

# LESSON 10 OF 20 - Add the Echo Pulse
# READ ALOUD:
# This is the proposed signature mechanic. The pulse is not just a visual flash:
# it reveals selected hidden objects and briefly stuns nearby enemies. A
# cooldown makes the choice meaningful instead of allowing constant use. We
# can measure distance with Vector2.distance_to. First implement the rule with
# a radius and a timer; later add sound, a ring animation, and accessibility
# options for flashing or screen effects. The pulse should clearly tell the
# player what it affected. We need to verify during playtesting that using it
# creates interesting decisions rather than becoming a routine button press.
#
# TOOLS: Vector2.distance_to, timers, loops, methods.
# IMPLEMENT: add cooldown state and pulse effect to nearby enemies.
# DESTINATION: player.py cooldown state; main.py pulse input; enemy.py stun.
ECHO_PULSE_SNIPPET = r'''
if player.echo_cooldown <= 0:
    player.echo_cooldown = ECHO_COOLDOWN
    world.reveal_hidden(3.0)
    for enemy in enemies:
        distance = pygame.Vector2(player.rect.center).distance_to(enemy.rect.center)
        if distance <= ECHO_RADIUS:
            enemy.stun(0.8)
'''

# LESSON 11 OF 20 - Reveal hidden world objects
# READ ALOUD:
# The World owns map features, so hidden relics belong there rather than in
# Player movement code. A reveal timer controls how long they are visible.
# Each frame reduces the timer toward zero. During drawing, show relics only
# while the timer is active. Keep their collision rectangles in world space;
# subtract the camera offset only when drawing. This is a small example of
# separating data, rules, and rendering: World stores and draws the relics,
# the pulse changes reveal state, and the camera transforms their display.
#
# TOOLS: Pygame surfaces, Rect, timers, camera conversion.
# IMPLEMENT: add one hidden relic and reveal timer; draw it while revealed.
# DESTINATION: world.py, initialization, reveal/tick methods, and draw method.
HIDDEN_RELIC_SNIPPET = r'''
self.hidden_relics = [pygame.Rect(600, 200, 28, 28)]
self.revealed_time = 0.0

def reveal_hidden(self, seconds):
    self.revealed_time = max(self.revealed_time, seconds)

def tick(self, dt):
    self.revealed_time = max(0, self.revealed_time - dt)

# In draw(), only when revealed_time > 0:
for relic in self.hidden_relics:
    screen_rect = relic.move(-camera_x, -camera_y)
    pygame.draw.rect(screen, (80, 230, 180), screen_rect)
'''

# LESSON 12 OF 20 - Add a pickup
# READ ALOUD:
# A pickup is a Sprite with an image, a rectangle, and a simple effect. Pygame
# Sprite groups let us remove an item with kill() after it is collected. The
# collection rule belongs in a method so the main loop can ask the item to
# apply its effect without knowing every item detail. Start with a healing
# pickup. Once the pattern works, more items can be added without changing
# collision handling. Avoid adding a complex inventory until a real design
# need appears; a small first game can make rewards immediate.
#
# TOOLS: pygame.sprite.Sprite, Surface, draw.circle, Sprite.kill.
# IMPLEMENT: create one pickup type and collect it on overlap.
# DESTINATION: items.py (new); main.py checks player/pickup rectangles.
PICKUP_SNIPPET = r'''
class Pickup(pygame.sprite.Sprite):
    def __init__(self, rect, amount=1):
        super().__init__()
        self.amount = amount
        self.image = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.circle(self.image, (80, 230, 180), self.image.get_rect().center,
                           min(rect.size) // 2)
        self.rect = self.image.get_rect(topleft=rect.topleft)

    def collect(self, player):
        player.heal(self.amount)
        self.kill()
'''

# LESSON 13 OF 20 - Make a boss encounter readable
# READ ALOUD:
# A boss is more than an enemy with a larger health number. Its attacks need
# readable preparation, a dangerous moment, and a recovery window. Represent
# this with explicit states such as idle, wind-up, attack, and recovery. A
# timer moves the boss between states. Start with one attack pattern and make
# its danger area visible before it causes damage. Once that is fair and
# understandable, a second pattern can create variety. We should not write
# two complex attacks at once; test one pattern before adding the next.
#
# TOOLS: enums or named states, timers, pygame.Rect hitboxes, state machines.
# IMPLEMENT: add a wind-up and recovery timer for one boss attack.
# DESTINATION: enemy.py, a dedicated AbyssalGuardian class.
BOSS_STATE_SNIPPET = r'''
class AbyssalGuardian(Enemy):
    def __init__(self, *args):
        super().__init__(*args)
        self.state = "windup"
        self.state_time = 1.0
        self.health = 20

    def update(self, dt, player, walls):
        self.state_time -= dt
        if self.state == "windup" and self.state_time <= 0:
            self.state = "attack"
            self.state_time = 0.25
            self.attack_rect = pygame.Rect(0, 0, 110, 70)
            self.attack_rect.center = player.rect.center
        elif self.state == "attack" and self.state_time <= 0:
            self.state = "recovery"
            self.state_time = 1.0
'''

# LESSON 14 OF 20 - Name the game's states
# READ ALOUD:
# The game can be on a title screen, in active play, paused, won, or lost. If
# each state is represented by unrelated booleans, combinations can contradict
# each other. An Enum gives the game one current state from a known set. Input
# and drawing can respond to that state. In this small change, define the names
# first and replace one existing Boolean or branch. Do not build every menu
# interaction at once; this model gives later menu work a clear foundation.
#
# TOOLS: Python Enum, conditional branches, event handling.
# IMPLEMENT: define the states and add a title-to-playing transition.
# DESTINATION: game_state.py (new); main.py stores and changes current state.
GAME_STATES_SNIPPET = r'''
from enum import Enum, auto

class GameState(Enum):
    TITLE = auto()
    PLAYING = auto()
    PAUSED = auto()
    VICTORY = auto()
    DEFEAT = auto()
'''

# LESSON 15 OF 20 - Show a HUD and state messages
# READ ALOUD:
# The player should not need to guess how much health remains or whether a run
# has ended. The HUD presents essential information during play; state screens
# communicate title, pause, victory, and defeat. Pygame fonts render text into
# surfaces that can be blitted. Drawing helpers should display supplied values
# but should not change gameplay state. That separation lets us revise layout
# without accidentally changing health or run outcomes. Start with a health
# label and a centered message; add polished panels and buttons later.
#
# TOOLS: pygame.font.Font, Surface.blit, Rect.center, draw.rect.
# IMPLEMENT: draw a health bar from health/max_health and a reusable message.
# DESTINATION: ui.py (new); called from main.py after world and sprites draw.
HUD_SNIPPET = r'''
def draw_health(screen, font, health, maximum):
    label = font.render(f"Health {health}/{maximum}", True, (245, 245, 250))
    screen.blit(label, (20, 18))
    x, y, width, height = 20, 48, 180, 14
    pygame.draw.rect(screen, (65, 35, 50), (x, y, width, height))
    filled = round(width * health / max(1, maximum))
    pygame.draw.rect(screen, (220, 65, 85), (x, y, filled, height))
'''

# LESSON 16 OF 20 - Save settings safely
# READ ALOUD:
# Saves should contain only information that needs to survive closing the
# game. Settings are a good first example. JSON converts simple Python values
# to readable text. A save may be missing or damaged, so loading must fall back
# to defaults instead of crashing. We validate that the loaded top-level value
# is a dictionary and accept only expected keys. Writing to a temporary file
# and replacing the old save reduces the chance of leaving a half-written file.
# The save location should eventually use the operating system's user-data
# directory rather than the game install folder.
#
# TOOLS: json, pathlib.Path, exceptions, dictionaries.
# IMPLEMENT: load defaults if no valid settings file exists.
# DESTINATION: save_data.py (new); main.py loads at startup and saves on exit.
SAVE_SNIPPET = r'''
DEFAULTS = {"music_volume": 0.7, "sfx_volume": 0.8, "fullscreen": False}

def load_save(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return DEFAULTS.copy()
        result = DEFAULTS.copy()
        for key in DEFAULTS:
            if key in data and isinstance(data[key], type(DEFAULTS[key])):
                result[key] = data[key]
        return result
    except (OSError, ValueError, TypeError):
        return DEFAULTS.copy()
'''

# LESSON 17 OF 20 - Connect a complete run
# READ ALOUD:
# A game needs a reason to start and a clear way to finish. A run can begin
# from the title, continue through exploration and combat, and end in victory
# or defeat. The objective should be explicit: for this scope, defeat the
# Guardian and reach the exit. Restart should reset run-specific objects
# without restarting the application. A state machine makes those transitions
# visible. We will add one outcome check and one restart action, then play from
# title to ending. This is the first point where the project should feel like
# a small complete game rather than a collection of mechanics.
#
# TOOLS: Enum state, booleans, event handling, object construction.
# IMPLEMENT: add defeat/victory checks and recreate the run on restart.
# DESTINATION: main.py; keep create_run() responsible for new run objects.
RUN_FLOW_SNIPPET = r'''
if player.dead:
    state = GameState.DEFEAT
elif boss.health <= 0 and player.rect.colliderect(world.exit_rect):
    state = GameState.VICTORY

if state in (GameState.VICTORY, GameState.DEFEAT) and event.key == pygame.K_r:
    player, world, enemies, pickups, boss = create_run()
    state = GameState.PLAYING
'''

# LESSON 18 OF 20 - Test game rules without opening a window
# READ ALOUD:
# Bugs in pure rules are easier to catch when a test can call a method directly
# without opening the game. Tests should check outcomes that matter: healing
# cannot exceed maximum health, invulnerability prevents immediate repeat
# damage, the camera stays within the map, and save loading handles bad data.
# We can use Python's unittest or pytest; choose one and document it. This
# example shows what to test, not a demand to test every drawing pixel. Keep
# important rules small and deterministic so they are practical to verify.
#
# TOOLS: unittest/pytest, assertions, test fixtures.
# IMPLEMENT: write one test for health limits and run it.
# DESTINATION: tests/test_game_rules.py (new test directory/file).
TEST_SNIPPET = r'''
def test_healing_stops_at_maximum(player):
    player.health = player.max_health - 1
    player.heal(5)
    assert player.health == player.max_health

def test_invulnerability_blocks_repeat_damage(player):
    player.take_damage(1)
    player.take_damage(1)
    assert player.health == player.max_health - 1
'''

# LESSON 19 OF 20 - Package and verify the game
# READ ALOUD:
# Running from a developer's folder does not prove someone else can play. A
# packaged build needs the Python runtime or a supported packaging setup, the
# game code, and every required asset. Packaging tools vary by operating
# system; choose a target platform, create a repeatable build, and test it on
# a clean machine that has no project environment. Check startup, controls,
# audio, save paths, and a full run. Also audit all art, fonts, music, sounds,
# and libraries for distribution rights. Record attribution where required.
# Code cannot substitute for permission to redistribute an asset.
#
# TOOLS: packaging tool chosen for target OS, clean-machine smoke testing,
# license inventory, build/version records.
# IMPLEMENT: document target platform and produce one clean test build.
# DESTINATION: packaging configuration/build script and release checklist.
PACKAGING_CHECKS = (
    "Choose supported operating system(s) and minimum requirements",
    "Bundle runtime dependencies and all required assets",
    "Test launch, settings, save path, and a full run on a clean machine",
    "Record asset sources, creator names, licenses, and attribution",
)

# LESSON 20 OF 20 - Make a handoff people can use
# READ ALOUD:
# A release needs clear instructions and accurate presentation. A README
# explains how to install and launch the development version, the controls,
# supported requirements, credits, and where to report problems. A store or
# download page also needs screenshots and gameplay footage that match the
# actual game. We should not promise features that are not in the build. A
# release tag and changelog make it possible to identify what was shipped and
# explain later fixes. The final check is a person unfamiliar with the project
# downloading it, launching it, understanding the controls, and finishing a
# run without help from the developer.
#
# TOOLS: Markdown, screenshots/video capture, version tags, release notes.
# IMPLEMENT: write install/run instructions and the actual control list.
# DESTINATION: README.md, credits/licenses, store page, changelog/release tag.
README_TEMPLATE = r'''
# Echoes of the Abyss

## Play
Install dependencies with `python -m pip install -r requirements.txt`.
Run `python main.py`.

## Controls
Arrow keys: move; J: attack; K: Echo Pulse; Esc: pause; R: restart after a run.

## Credits and licenses
List every distributed asset and dependency with creator, source, license,
and required attribution. Include license files where required.
'''

# TEACHER NOTES - Dependencies and scope
# These lessons introduce all major code areas from the earlier reference:
# project setup; settings; main guard; camera; world drawing; player health and
# attack; enemy health and damage; contact damage; Echo Pulse; hidden content;
# pickups; boss behavior; game states; HUD; saves; run flow; tests; packaging;
# and README/release materials.
#
# Keep each implementation task to the stated small change. The larger
# systems still need follow-up lessons: second boss attack, enemy telegraphs,
# audio/animation/effects, real settings controls, room design, balance,
# accessible options, and platform-specific packaging. Those cannot fit into
# one five-minute student implementation block and should be taught as their
# own short increments.
#
# The snippets require integration and review before use. In particular,
# create_run(), the actual boss hit/damage cycle, room/exit design, audio,
# settings UI, save-directory selection, and asset loading must be completed
# for the chosen release. A code listing alone cannot make the game polished;
# playtesting, art/audio creation or licensing, and release verification remain
# part of the work.
