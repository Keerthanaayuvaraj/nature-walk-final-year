from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import math
import time

# --- 0. INITIALIZE ---
random.seed(time.time())
app = Ursina()

# --- 1. ATMOSPHERE ---
window.fps_counter.enabled = False 
scene.fog_color = color.rgb(230, 240, 250)
scene.fog_density = (150, 1000)
sky = Sky(color=color.rgb(160, 210, 255))
sun = DirectionalLight()
sun.look_at(Vec3(1, -1, 1))

# --- 2. ASSETS & UI ---
path_tex = 'assets/Ground086_1K-JPG_Color.jpg'
flower_bed_model = 'assets/nature/flower_bed/scene.gltf'
bush_models = ['assets/nature/bush2/scene.gltf', 'assets/nature/bush3/scene.gltf']
tree_model = 'assets/nature/scene.gltf'

chapters = ["Chapter 1: The Awakening", "Chapter 2: Whispers of the Woods", "Chapter 3: The Golden Gate"]
chapter_text = Text(text="", origin=(0,0), y=0.35, scale=2, color=color.gold, background=True)

score = 0
score_text = Text(text=f'Melody Points: {score}', position=(-0.85, 0.45), scale=1.5, color=color.gold)

# --- 3. PLAYER INITIALIZATION (Moved up to prevent NameError) ---
player = FirstPersonController(y=6, speed=6, position=(0, 6, -30), height=5.0)

# --- 4. MAGIC SYSTEMS ---
spawned_items = []
particles = []
chords = []
chord_textures = ['points/c1.png', 'points/c2.png']

def spawn_falling_magic(is_sparkle=True):
    # Spawns magic in a radius around and ahead of the player
    spawn_x = player.x + random.uniform(-40, 40)
    spawn_z = player.z + random.uniform(10, 60)
    spawn_y = random.uniform(15, 25)
    
    if is_sparkle:
        p = Entity(
            model='sphere', 
            color=color.gold, 
            scale=random.uniform(0.05, 0.12), 
            position=(spawn_x, spawn_y, spawn_z)
        )
        p.is_sparkle = True
    else:
        p = Entity(
            model='quad', 
            color=random.choice([color.hex('#456e3a'), color.hex('#5d8a4d')]),
            position=(spawn_x, spawn_y, spawn_z),
            scale=random.uniform(0.1, 0.18),
            rotation=(random.randint(0,360), random.randint(0,360), random.randint(0,360))
        )
        p.is_sparkle = False
        
    p.fall_speed = random.uniform(1.5, 3.5)
    particles.append(p)

def spawn_chord(pos, tex):
    c = Entity(
        model='quad', 
        texture=tex, 
        position=pos, 
        scale=2.5, 
        billboard=True,
        transparent=True,
        color=color.white
    )
    c.start_y = pos[1]
    chords.append(c)

# --- 5. WORLD GENERATION ---
MAX_DISTANCE = 500 
PATH_BUFFER = 22 

ground = Entity(model='cube', scale=(2000, 1, 2000), position=(0, -0.5, 0), 
                texture='assets/Grass005_1K-JPG_Color.jpg', texture_scale=(200,200), collider='box')

def get_path_x(z):
    return math.sin(z / 70) * 12

for z in range(0, MAX_DISTANCE + 150, 20):
    curr_x = get_path_x(z)
    Entity(model='plane', scale=(14, 1, 21), position=(curr_x, 0.01, z), texture=path_tex)
    
    if z % 60 == 0 and z > 0 and z < MAX_DISTANCE:
        spawn_chord(pos=(curr_x, 3, z), tex=random.choice(chord_textures))

    for _ in range(12): 
        side = random.choice([-1, 1])
        dist = random.uniform(PATH_BUFFER, 130) 
        spawn_pos = (curr_x + (side * dist), -0.5, z)
        
        rand_val = random.random()
        if rand_val < 0.4:
            item = Entity(model=flower_bed_model, position=spawn_pos, scale=random.uniform(2.5, 4.0))
        elif rand_val < 0.8:
            item = Entity(model=random.choice(bush_models), position=spawn_pos, scale=random.uniform(2.0, 3.5))
        else:
            item = Entity(model=tree_model, position=spawn_pos, scale=random.uniform(2.8, 4.2))
        
        item.start_scale = item.scale_y
        item.enabled = False
        item.rotation_y = random.randint(0, 360)
        spawned_items.append(item)

# Pre-spawn magic rain (Now player is defined, so this won't crash)
for _ in range(200): 
    spawn_falling_magic(is_sparkle=random.choice([True, False]))

# --- 6. THE GATE & PUZZLE ---
gate_pos = (get_path_x(MAX_DISTANCE), 0, MAX_DISTANCE)
gate_container = Entity(position=gate_pos)
my_gate_model = Entity(model='assets/gate/scene.gltf', parent=gate_container, scale=6)
gate_blocker = Entity(model='cube', scale=(40, 20, 1), position=(gate_pos[0], 5, gate_pos[2]), color=color.clear, collider='box')

icon_textures = ['assets/icons/flower.png', 'assets/icons/leaf.png', 'assets/icons/sunflower.png']
puzzle_items = icon_textures * 2
random.shuffle(puzzle_items)
memory_ui = Entity(enabled=False, parent=camera.ui)
puzzle_panel = Entity(parent=memory_ui, model='quad', scale=(0.8, 0.6), color=color.black66, position=(0,0,1))
title_text = Text(parent=memory_ui, text="Match the Nature Spirits", origin=(0,0), y=0.25, scale=1.5)
buttons, selected, found = [], [], 0

def check_match(b):
    global found
    if b in selected or b.is_matched or len(selected) >= 2: return
    b.icon_entity.enabled = True
    b.color = color.gray
    selected.append(b)
    if len(selected) == 2:
        if selected[0].val == selected[1].val:
            for s in selected:
                s.is_matched = True
                s.animate_color(color.rgb(144, 238, 144), duration=0.3) 
            found += 1
            if found == 3: complete_puzzle()
            selected.clear()
        else: invoke(reset_buttons, delay=0.8)

def reset_buttons():
    for b in buttons:
        if not b.is_matched:
            b.icon_entity.enabled = False
            b.color = color.azure
    selected.clear()

def complete_puzzle():
    puzzle_panel.animate_rotation_y(180, duration=0.8)
    invoke(setattr, title_text, 'text', "PATHWAY OPENED", delay=0.4)
    invoke(memory_ui.animate_y, 1.5, duration=1.2, delay=1.5)
    invoke(gate_container.animate_y, -40, duration=8, curve=curve.in_out_expo, delay=2.5)
    invoke(destroy, gate_blocker, delay=2.5)
    invoke(setattr, player, 'enabled', True, delay=6)
    invoke(setattr, mouse, 'locked', True, delay=6)

for i in range(6):
    btn = Button(parent=puzzle_panel, scale=(0.18, 0.22), x=(i % 3) * 0.25 - 0.25, y=(i // 3) * -0.3 + 0.15, color=color.azure)
    btn.val = puzzle_items[i]
    btn.icon_entity = Entity(parent=btn, model='quad', texture=btn.val, scale=0.7, z=-0.02, enabled=False)
    btn.is_matched = False
    btn.on_click = Func(check_match, btn)
    buttons.append(btn)

# --- 7. MAIN UPDATE LOOP ---
def update():
    global score
    t = time.time()
    
    prog = clamp(player.z / MAX_DISTANCE, 0, 1)
    if prog < 0.3: chapter_text.text = chapters[0]
    elif prog < 0.7: chapter_text.text = chapters[1]
    else: chapter_text.text = chapters[2]
    chapter_text.alpha = max(0, 1 - (prog * 3 % 1))

    for item in spawned_items:
        dist = distance_xz(player.position, item.position)
        item.enabled = (dist < 280)
        if item.enabled:
            slow_sine = math.sin(t * 0.4 + item.x) 
            item.scale_y = item.start_scale + (slow_sine * 0.01)
            item.rotation_z = slow_sine * 0.4

    for p in particles:
        p.y -= time.dt * (p.fall_speed * 0.6)
        p.x += math.sin(t + p.z) * 0.01
        
        if p.is_sparkle:
            p.alpha = 0.4 + math.sin(t * 4 + p.x) * 0.4
        else:
            p.rotation_x += 25 * time.dt
        
        if p.y < 0:
            p.y = random.uniform(20, 30)
            p.x = player.x + random.uniform(-40, 40)
            p.z = player.z + random.uniform(10, 60)

    for c in chords[:]: 
        c.y = c.start_y + math.sin(t * 1.2) * 0.15
        if distance(player.position, c.position) < 5:
            score += 1
            score_text.text = f'Melody Points: {score}'
            c.animate_scale(0, duration=0.2)
            chords.remove(c)
            destroy(c, delay=0.3)

    if distance_xz(player.position, gate_pos) < 12 and gate_container.y >= 0:
        if not memory_ui.enabled:
            memory_ui.enabled = True
            player.enabled = False
            mouse.locked = False

def input(key):
    if key == 'escape': application.quit()

app.run()