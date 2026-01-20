from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random
import math
import time

random.seed(time.time())
app = Ursina()

# --- 1. ATMOSPHERE ---
scene.fog_color = color.rgb(150, 160, 140) 
scene.fog_density = (10, 250) 
sky = Sky(color=color.rgb(190, 210, 230))

# --- 2. THE WORLD ---
ground = Entity(model='cube', scale=(2000, 1, 2000), position=(0, -0.5, 0), 
                texture='assets/Grass005_1K-JPG_Color.jpg', texture_scale=(200,200), collider='box')

def get_path_x(z): return math.sin(z / 60) * 12 

for z in range(0, 1400, 2): 
    curr_x = get_path_x(z)
    Entity(model='plane', scale=(8.5, 1, 2.2), position=(curr_x, 0.01, z), texture='assets/Ground086_1K-JPG_Color.jpg')

# --- 3. THE GATE & THE GLOW ---
GATE_Z = 50 # Set to 900 for final walk
gate_container = Entity(position=(get_path_x(GATE_Z), 0, GATE_Z))
my_gate_model = Entity(model='assets/gate/scene.gltf', parent=gate_container, scale=5)
gate_blocker = Entity(model='cube', scale=(15, 10, 1), position=(get_path_x(GATE_Z), 5, GATE_Z), color=color.clear, collider='box')

# Luminous Glow (Visible after puzzle)
gate_glow = Entity(model='quad', position=(get_path_x(GATE_Z), 5, GATE_Z + 1), 
                   scale=0, texture='radial_gradient', color=color.gold, add_mode=True, enabled=False)

# --- 4. PUZZLE SETUP ---
icon_textures = ['assets/icons/flower.png', 'assets/icons/leaf.png', 'assets/icons/sunflower.png']
puzzle_items = icon_textures * 2
random.shuffle(puzzle_items)

memory_ui = Entity(enabled=False, parent=camera.ui)

# IMPORTANT: Buttons must be children of this panel to flip with it
puzzle_panel = Entity(parent=memory_ui, model='quad', scale=(0.8, 0.6), color=color.black66, position=(0,0,1))
title_text = Text(parent=memory_ui, text="Match the Nature Spirits", origin=(0,0), y=0.25, scale=1.5)

buttons = []
selected = []
found = 0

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
            selected.clear()
            if found == 3: complete_puzzle()
        else:
            invoke(reset_buttons, delay=0.8)

def reset_buttons():
    for b in buttons:
        if not b.is_matched:
            b.icon_entity.enabled = False
            b.color = color.azure
    selected.clear()

def complete_puzzle():
    # 1. Flip the Panel
    puzzle_panel.animate_rotation_y(180, duration=0.8, curve=curve.in_out_quad)
    
    # Hide buttons and show congrats during the flip
    for b in buttons:
        b.animate_scale(0, duration=0.3)
    
    invoke(setattr, title_text, 'text', "CONGRATULATIONS", delay=0.4)
    invoke(setattr, title_text, 'color', color.gold, delay=0.4)
    invoke(setattr, title_text, 'scale', 2, delay=0.4)

    # 2. Gate Action
    gate_container.animate_y(-40, duration=7, curve=curve.in_out_expo)
    destroy(gate_blocker)
    
    # 3. Trigger the Glow
    gate_glow.enabled = True
    gate_glow.animate_scale(40, duration=5)
    
    # 4. Environment Shift
    camera.shake(duration=4, magnitude=2)
    scene.fog_color = color.rgb(20, 20, 25) 
    scene.fog_density = (1, 45) 
    sky.animate_color(color.black, duration=5)
    
    # 5. Close UI and resume
    invoke(setattr, memory_ui, 'enabled', False, delay=5)
    invoke(setattr, player, 'enabled', True, delay=5)
    invoke(setattr, mouse, 'locked', True, delay=5)

# Create buttons as children of the panel
for i in range(6):
    btn = Button(
        parent=puzzle_panel, # Attached to panel
        scale=(0.18, 0.22), 
        x=(i % 3) * 0.25 - 0.25, 
        y=(i // 3) * -0.3 + 0.15, 
        color=color.azure,
        z=-0.01
    )
    btn.val = puzzle_items[i]
    btn.icon_entity = Entity(parent=btn, model='quad', texture=btn.val, scale=0.7, z=-0.02, enabled=False)
    btn.is_matched = False
    btn.on_click = Func(check_match, btn)
    buttons.append(btn)

# --- 5. PLAYER ---
player = FirstPersonController(y=2, speed=12) 
player.cursor.visible = False

def update():
    dist = distance(player.position, gate_container.position)
    if dist < 10 and gate_container.y >= 0:
        if not memory_ui.enabled:
            memory_ui.enabled = True
            player.enabled = False 
            mouse.locked = False
            mouse.visible = True
    else:
        if not mouse.locked and not memory_ui.enabled:
            mouse.locked = True

app.run()