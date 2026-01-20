# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController
# import random
# import math
# import time

# # --- 0. INITIALIZE ---
# random.seed(time.time())
# app = Ursina()

# # --- 1. ATMOSPHERE ---
# window.fps_counter.enabled = True 
# # FIX: If fog starts at 30 and ends at 250, but sky is at 500, fog hides the sky.
# # We set a very far fog end to keep the sky visible.
# scene.fog_color = color.rgb(150, 160, 140) 
# scene.fog_density = (10, 1500) # Increased end distance so sky isn't eaten by fog

# # Dedicated Sky Entity
# sky = Sky(color=color.rgb(190, 210, 230))

# # --- 2. THE FLOOR ---
# ground = Entity(
#     model='cube', 
#     scale=(2000, 1, 2000), 
#     position=(0, -0.5, 0), 
#     texture='assets/Grass005_1K-JPG_Color.jpg', 
#     texture_scale=(200,200), 
#     collider='box' 
# )

# # --- 3. THE VISUAL PATH, FLOWERS, & TREES ---
# path_tex = 'assets/Ground086_1K-JPG_Color.jpg'
# MAX_DISTANCE = 900 # The long walk to the gate

# def get_path_x(z):
#     return math.sin(z / 60) * 12 

# # Generate path, flowers, and trees (Path continues for 500 units after gate)
# for z in range(0, MAX_DISTANCE + 500, 2): 
#     curr_x = get_path_x(z)
#     Entity(model='plane', scale=(8.5, 1, 2.2), position=(curr_x, 0.01, z), texture=path_tex)

#     if z < MAX_DISTANCE: 
#         if z % 12 == 0:
#             for _ in range(2):
#                 flower_x = curr_x + (random.choice([-1, 1]) * random.uniform(6, 12))
#                 Entity(model='quad', color=random.choice([color.magenta, color.yellow, color.white, color.cyan]),
#                        position=(flower_x, 0.1, z), rotation_x=90, scale=random.uniform(0.2, 0.4), double_sided=True)

#         if z % 30 == 0:
#             for side in [-1, 1]:
#                 tree_x = curr_x + (side * random.uniform(15, 35))
#                 Entity(model='assets/nature/scene.gltf', position=(tree_x, 0, z), 
#                        scale=random.uniform(0.8, 1.2), rotation_y=random.randint(0, 360))

# # --- 4. WORLD END BOUNDARY & GATE ---
# gate_container = Entity(position=(get_path_x(MAX_DISTANCE), 0, MAX_DISTANCE))
# my_gate_model = Entity(model='assets/gate/scene.gltf', parent=gate_container, scale=5, color=color.white)

# # Invisible wall to stop player
# gate_blocker = Entity(model='cube', scale=(15, 10, 1), position=(get_path_x(MAX_DISTANCE), 5, MAX_DISTANCE), 
#                       color=color.clear, collider='box')

# # Luminous Glow (Appears after puzzle)
# gate_glow = Entity(
#     model='quad', 
#     position=(get_path_x(MAX_DISTANCE), 5, MAX_DISTANCE + 1), 
#     scale=0, 
#     texture='radial_gradient', 
#     color=color.gold, 
#     add_mode=True, 
#     enabled=False
# )

# # --- 5. ENHANCED PUZZLE LOGIC (FLIPPING BOARD) ---
# icon_textures = ['assets/icons/flower.png', 'assets/icons/leaf.png', 'assets/icons/sunflower.png']
# puzzle_items = icon_textures * 2
# random.shuffle(puzzle_items)

# memory_ui = Entity(enabled=False, parent=camera.ui)
# # The Panel that flips
# puzzle_panel = Entity(parent=memory_ui, model='quad', scale=(0.8, 0.6), color=color.black66, position=(0,0,1))
# title_text = Text(parent=memory_ui, text="Match the Nature Spirits", origin=(0,0), y=0.25, scale=1.5)

# buttons = []
# selected = []
# found = 0

# def check_match(b):
#     global found
#     if b in selected or b.is_matched or len(selected) >= 2: return
    
#     b.icon_entity.enabled = True
#     b.color = color.gray
#     selected.append(b)
    
#     if len(selected) == 2:
#         if selected[0].val == selected[1].val:
#             for s in selected:
#                 s.is_matched = True
#                 s.animate_color(color.rgb(144, 238, 144), duration=0.3) 
#             found += 1
#             selected.clear()
#             if found == 3: complete_puzzle()
#         else:
#             invoke(reset_buttons, delay=0.8)

# def reset_buttons():
#     for b in buttons:
#         if not b.is_matched:
#             b.icon_entity.enabled = False
#             b.color = color.azure
#     selected.clear()

# def complete_puzzle():
#     # 1. Flip the Panel
#     puzzle_panel.animate_rotation_y(180, duration=0.8, curve=curve.in_out_quad)
    
#     # Hide buttons during the flip
#     for b in buttons:
#         b.animate_scale(0, duration=0.3)
    
#     # Update UI Text to Congratulations halfway through flip
#     invoke(setattr, title_text, 'text', "CONGRATULATIONS", delay=0.4)
#     invoke(setattr, title_text, 'color', color.gold, delay=0.4)
#     invoke(setattr, title_text, 'scale', 2, delay=0.4)

#     # 2. Cinematic Gate Disappearance & Glow
#     gate_container.animate_y(-40, duration=7, curve=curve.in_out_expo)
#     destroy(gate_blocker)
    
#     gate_glow.enabled = True
#     gate_glow.animate_scale(40, duration=5)
    
#     # 3. Environment Shift
#     camera.shake(duration=5, magnitude=2)
#     scene.fog_color = color.rgb(20, 20, 25) 
#     scene.fog_density = (1, 45) 
#     sky.animate_color(color.black, duration=5)
    
#     # 4. Return control to player
#     invoke(setattr, memory_ui, 'enabled', False, delay=5)
#     invoke(setattr, player, 'enabled', True, delay=5)
#     invoke(setattr, mouse, 'locked', True, delay=5)

# # Build 3x2 Grid attached to puzzle_panel
# for i in range(6):
#     btn = Button(
#         parent=puzzle_panel, 
#         scale=(0.18, 0.22), 
#         x=(i % 3) * 0.25 - 0.25, 
#         y=(i // 3) * -0.3 + 0.15, 
#         color=color.azure,
#         z=-0.01
#     )
#     btn.val = puzzle_items[i]
#     btn.icon_entity = Entity(parent=btn, model='quad', texture=btn.val, scale=0.7, z=-0.02, enabled=False)
#     btn.is_matched = False
#     btn.on_click = Func(check_match, btn)
#     buttons.append(btn)

# # --- 6. PLAYER ---
# player = FirstPersonController(y=2, speed=12) 
# player.cursor.visible = False

# def input(key):
#     if key == 'escape': application.quit()

# def update():
#     dist = distance(player.position, gate_container.position)
#     if dist < 12 and gate_container.y >= 0:
#         if not memory_ui.enabled:
#             memory_ui.enabled = True
#             player.enabled = False 
#             mouse.locked = False
#             mouse.visible = True
#     else:
#         if not mouse.locked and not memory_ui.enabled:
#             mouse.locked = True
#             mouse.visible = False

# app.run()



# 18/1/25 final

# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController
# import random
# import math
# import time

# # --- 0. INITIALIZE ---
# random.seed(time.time())
# app = Ursina()

# # --- 1. ATMOSPHERE ---
# window.fps_counter.enabled = True 
# scene.fog_color = color.rgb(150, 160, 140) 
# scene.fog_density = (10, 1500) 
# sky = Sky(color=color.rgb(190, 210, 230))

# # --- 2. THE FLOOR ---
# ground = Entity(model='cube', scale=(2000, 1, 2000), position=(0, -0.5, 0), 
#                 texture='assets/Grass005_1K-JPG_Color.jpg', texture_scale=(200,200), collider='box')

# # --- 3. THE VISUAL PATH, FLOWERS, & TREES ---
# path_tex = 'assets/Ground086_1K-JPG_Color.jpg'
# MAX_DISTANCE = 900 

# def get_path_x(z):
#     return math.sin(z / 60) * 12 

# for z in range(0, MAX_DISTANCE + 500, 2): 
#     curr_x = get_path_x(z)
#     Entity(model='plane', scale=(8.5, 1, 2.2), position=(curr_x, 0.01, z), texture=path_tex)
#     if z < MAX_DISTANCE: 
#         if z % 12 == 0:
#             for _ in range(2):
#                 flower_x = curr_x + (random.choice([-1, 1]) * random.uniform(6, 12))
#                 Entity(model='quad', color=random.choice([color.magenta, color.yellow, color.white, color.cyan]),
#                        position=(flower_x, 0.1, z), rotation_x=90, scale=random.uniform(0.2, 0.4), double_sided=True)
#         if z % 30 == 0:
#             for side in [-1, 1]:
#                 tree_x = curr_x + (side * random.uniform(15, 35))
#                 Entity(model='assets/nature/scene.gltf', position=(tree_x, 0, z), 
#                        scale=random.uniform(0.8, 1.2), rotation_y=random.randint(0, 360))

# # --- 4. WORLD END BOUNDARY & GATE ---
# gate_container = Entity(position=(get_path_x(MAX_DISTANCE), 0, MAX_DISTANCE))
# my_gate_model = Entity(model='assets/gate/scene.gltf', parent=gate_container, scale=5, color=color.white)
# gate_blocker = Entity(model='cube', scale=(15, 10, 1), position=(get_path_x(MAX_DISTANCE), 5, MAX_DISTANCE), 
#                       color=color.clear, collider='box')

# gate_glow = Entity(model='quad', position=(get_path_x(MAX_DISTANCE), 5, MAX_DISTANCE + 1), 
#                    scale=0, texture='radial_gradient', color=color.gold, add_mode=True, enabled=False)

# # --- 5. PUZZLE LOGIC & FUNCTIONS ---
# icon_textures = ['assets/icons/flower.png', 'assets/icons/leaf.png', 'assets/icons/sunflower.png']
# puzzle_items = icon_textures * 2
# random.shuffle(puzzle_items)

# memory_ui = Entity(enabled=False, parent=camera.ui)
# puzzle_panel = Entity(parent=memory_ui, model='quad', scale=(0.8, 0.6), color=color.black66, position=(0,0,1))
# title_text = Text(parent=memory_ui, text="Match the Nature Spirits", origin=(0,0), y=0.25, scale=1.5)

# buttons = []
# selected = []
# found = 0

# def reset_buttons():
#     for b in buttons:
#         if not b.is_matched:
#             b.icon_entity.enabled = False
#             b.color = color.azure
#     selected.clear()

# def check_match(b):
#     global found
#     if b in selected or b.is_matched or len(selected) >= 2: return
#     b.icon_entity.enabled = True
#     b.color = color.gray
#     selected.append(b)
#     if len(selected) == 2:
#         if selected[0].val == selected[1].val:
#             for s in selected:
#                 s.is_matched = True
#                 s.animate_color(color.rgb(144, 238, 144), duration=0.3) 
#             found += 1
#             selected.clear()
#             if found == 3: complete_puzzle()
#         else:
#             invoke(reset_buttons, delay=0.8)

# def complete_puzzle():
#     # 1. Flip and Congratulate
#     puzzle_panel.animate_rotation_y(180, duration=0.8, curve=curve.in_out_quad)
#     for b in buttons: b.animate_scale(0, duration=0.3)
    
#     invoke(setattr, title_text, 'text', "CONGRATULATIONS", delay=0.4)
#     invoke(setattr, title_text, 'color', color.gold, delay=0.4)
#     invoke(setattr, title_text, 'scale', 2, delay=0.4)

#     # 2. Slide UI Upwards
#     invoke(memory_ui.animate_y, 1.5, duration=1.2, curve=curve.in_expo, delay=1.5)

#     # 3. Slide Down Gate (Pause for a sec then slide)
#     invoke(gate_container.animate_y, -40, duration=7, curve=curve.in_out_expo, delay=2.5)
#     invoke(destroy, gate_blocker, delay=2.5)
    
#     gate_glow.enabled = True
#     gate_glow.animate_scale(40, duration=5, delay=2.5)

#     # 4. Environment Change
#     invoke(camera.shake, duration=5, magnitude=2, delay=2.5)
#     invoke(setattr, scene, 'fog_color', color.rgb(20, 20, 25), delay=2.5)
#     invoke(setattr, scene, 'fog_density', (1, 45), delay=2.5)
#     invoke(sky.animate_color, color.black, duration=5, delay=2.5)

#     # 5. Return control
#     invoke(setattr, memory_ui, 'enabled', False, delay=6)
#     invoke(setattr, player, 'enabled', True, delay=6)
#     invoke(setattr, mouse, 'locked', True, delay=6)

# # Build Grid
# for i in range(6):
#     btn = Button(parent=puzzle_panel, scale=(0.18, 0.22), x=(i % 3) * 0.25 - 0.25, 
#                  y=(i // 3) * -0.3 + 0.15, color=color.azure, z=-0.01)
#     btn.val = puzzle_items[i]
#     btn.icon_entity = Entity(parent=btn, model='quad', texture=btn.val, scale=0.7, z=-0.02, enabled=False)
#     btn.is_matched = False
#     btn.on_click = Func(check_match, btn)
#     buttons.append(btn)

# # --- 6. PLAYER & INPUT ---
# player = FirstPersonController(y=2, speed=12) 
# player.cursor.visible = False

# def input(key):
#     if key == 'escape': application.quit()

# def update():
#     dist = distance(player.position, gate_container.position)
#     if dist < 12 and gate_container.y >= 0:
#         if not memory_ui.enabled:
#             memory_ui.enabled = True
#             player.enabled = False 
#             mouse.locked = False
#             mouse.visible = True
#     else:
#         if not mouse.locked and not memory_ui.enabled:
#             mouse.locked = True
#             mouse.visible = False

# app.run()




#19/1/25



# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController
# import random
# import math
# import time

# # --- 0. INITIALIZE ---
# random.seed(time.time())
# app = Ursina()

# # --- 1. ATMOSPHERE ---
# window.fps_counter.enabled = True 
# scene.fog_color = color.rgb(180, 200, 170) 
# scene.fog_density = (50, 1200)
# sky = Sky(color=color.rgb(200, 230, 255))

# # --- 2. THE FLOOR & BOUNDARIES ---
# ground = Entity(model='cube', scale=(2000, 1, 2000), position=(0, -0.5, 0), 
#                 texture='assets/Grass005_1K-JPG_Color.jpg', texture_scale=(200,200), collider='box')

# # Invisible walls
# left_wall = Entity(model='cube', scale=(1, 100, 2000), x=-60, color=color.clear, collider='box')
# right_wall = Entity(model='cube', scale=(1, 100, 2000), x=60, color=color.clear, collider='box')

# # --- 3. THE VISUAL PATH & LUSH MEADOW ---
# path_tex = 'assets/Ground086_1K-JPG_Color.jpg'
# flower_bed_model = 'assets/nature/flower_bed/scene.gltf'
# bush_models = ['assets/nature/bush2/scene.gltf', 'assets/nature/bush3/scene.gltf']
# tree_model = 'assets/nature/scene.gltf'

# MAX_DISTANCE = 900 

# def get_path_x(z):
#     return math.sin(z / 80) * 10 

# for z in range(0, MAX_DISTANCE + 500, 10): 
#     curr_x = get_path_x(z)
    
#     # THE PATH
#     Entity(model='plane', scale=(18, 1, 10.5), position=(curr_x, 0.01, z), texture=path_tex)
    
#     # THE DECORATION (High density: 45 items)
#     for _ in range(45): 
#         side = random.choice([-1, 1])
#         dist_from_path = random.uniform(15, 140) 
#         spawn_x = curr_x + (side * dist_from_path)
#         spawn_pos = (spawn_x, -0.5, z) 
        
#         rand_val = random.random()
        
#         if rand_val < 0.5: # FLOWERS
#             Entity(model=flower_bed_model, 
#                    position=spawn_pos, 
#                    scale=random.uniform(2.0, 3.5), 
#                    rotation_y=random.randint(0, 360))
        
#         elif rand_val < 0.99: # BUSHES
#             Entity(model=random.choice(bush_models), 
#                    position=spawn_pos, 
#                    scale=random.uniform(2.5, 4.0), 
#                    rotation_y=random.randint(0, 360))
                   
#         else: # SMALLER TREES
#             tree_dist = random.uniform(85, 150)
#             tree_x = curr_x + (side * tree_dist)
#             # TREE SCALE REDUCED: Now they feel like small garden trees
#             Entity(model=tree_model, 
#                    position=(tree_x, -0.5, z), 
#                    scale=random.uniform(2.5, 4.0), 
#                    rotation_y=random.randint(0, 360))

# # --- 4. WORLD END & GATE ---
# gate_pos = (get_path_x(MAX_DISTANCE), 0, MAX_DISTANCE)
# gate_container = Entity(position=gate_pos)
# my_gate_model = Entity(model='assets/gate/scene.gltf', parent=gate_container, scale=6)
# gate_blocker = Entity(model='cube', scale=(45, 20, 1), position=(gate_pos[0], 5, gate_pos[2]), 
#                       color=color.clear, collider='box')

# # --- 5. PUZZLE LOGIC (Keeping your existing logic) ---
# icon_textures = ['assets/icons/flower.png', 'assets/icons/leaf.png', 'assets/icons/sunflower.png']
# puzzle_items = icon_textures * 2
# random.shuffle(puzzle_items)

# memory_ui = Entity(enabled=False, parent=camera.ui)
# puzzle_panel = Entity(parent=memory_ui, model='quad', scale=(0.8, 0.6), color=color.black66, position=(0,0,1))
# title_text = Text(parent=memory_ui, text="Match the Nature Spirits", origin=(0,0), y=0.25, scale=1.5)

# buttons = []
# selected = []
# found = 0

# def reset_buttons():
#     for b in buttons:
#         if not b.is_matched:
#             b.icon_entity.enabled = False
#             b.color = color.azure
#     selected.clear()

# def check_match(b):
#     global found
#     if b in selected or b.is_matched or len(selected) >= 2: return
#     b.icon_entity.enabled = True
#     b.color = color.gray
#     selected.append(b)
#     if len(selected) == 2:
#         if selected[0].val == selected[1].val:
#             for s in selected:
#                 s.is_matched = True
#                 s.animate_color(color.rgb(144, 238, 144), duration=0.3) 
#             found += 1
#             selected.clear()
#             if found == 3: complete_puzzle()
#         else:
#             invoke(reset_buttons, delay=0.8)

# def complete_puzzle():
#     puzzle_panel.animate_rotation_y(180, duration=0.8, curve=curve.in_out_quad)
#     for b in buttons: b.animate_scale(0, duration=0.3)
#     invoke(setattr, title_text, 'text', "CONGRATULATIONS", delay=0.4)
#     invoke(setattr, title_text, 'color', color.gold, delay=0.4)
#     invoke(setattr, title_text, 'scale', 2, delay=0.4)
#     invoke(memory_ui.animate_y, 1.5, duration=1.2, curve=curve.in_expo, delay=1.5)
#     invoke(gate_container.animate_y, -40, duration=7, curve=curve.in_out_expo, delay=2.5)
#     invoke(destroy, gate_blocker, delay=2.5)
#     invoke(setattr, memory_ui, 'enabled', False, delay=6)
#     invoke(setattr, player, 'enabled', True, delay=6)
#     invoke(setattr, mouse, 'locked', True, delay=6)

# for i in range(6):
#     btn = Button(parent=puzzle_panel, scale=(0.18, 0.22), x=(i % 3) * 0.25 - 0.25, 
#                   y=(i // 3) * -0.3 + 0.15, color=color.azure, z=-0.01)
#     btn.val = puzzle_items[i]
#     btn.icon_entity = Entity(parent=btn, model='quad', texture=btn.val, scale=0.7, z=-0.02, enabled=False)
#     btn.is_matched = False
#     btn.on_click = Func(check_match, btn)
#     buttons.append(btn)

# # --- 6. PLAYER (TALLER VIEW) ---
# # Height set to 2.5 and position y set to 4 to give a high "eye level"
# player = FirstPersonController(y=4, speed=7, position=(0, 4, -30), height=2.5) 
# player.cursor.visible = False

# def input(key):
#     if key == 'escape': application.quit()

# def update():
#     dist = distance(player.position, gate_container.position)
#     if dist < 12 and gate_container.y >= 0:
#         if not memory_ui.enabled:
#             memory_ui.enabled = True
#             player.enabled = False 
#             mouse.locked = False
#             mouse.visible = True
#     else:
#         if not mouse.locked and not memory_ui.enabled:
#             mouse.locked = True
#             mouse.visible = False

# app.run()



'''this is fine'''
# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController
# import random
# import math
# import time

# # --- 0. INITIALIZE ---
# random.seed(time.time())
# app = Ursina()

# # --- 1. ATMOSPHERE (Calmer & Brighter) ---
# window.fps_counter.enabled = True 
# scene.fog_color = color.rgb(230, 240, 250) # Very light blue-ish fog
# scene.fog_density = (150, 1200) # Pushes fog back so you can see further
# sky = Sky(color=color.rgb(160, 210, 255)) # Clear blue sky

# # --- 2. THE FLOOR ---
# ground = Entity(model='cube', scale=(2000, 1, 2000), position=(0, -0.5, 0), 
#                 texture='assets/Grass005_1K-JPG_Color.jpg', texture_scale=(200,200), collider='box')

# # --- 3. ASSETS ---
# path_tex = 'assets/Ground086_1K-JPG_Color.jpg'
# flower_bed_model = 'assets/nature/flower_bed/scene.gltf'
# bush_models = ['assets/nature/bush2/scene.gltf', 'assets/nature/bush3/scene.gltf']
# tree_model = 'assets/nature/scene.gltf'
# bird_asset = 'assets/bird/scene.gltf'

# spawned_items = []

# def spawn_birds(parent_tree):
#     if random.random() < 0.5:
#         num_birds = random.randint(1, 2)
#         for i in range(num_birds):
#             bx, bz = random.uniform(-0.2, 0.2), random.uniform(-0.2, 0.2)
#             by = random.uniform(0.7, 0.8) 
#             try:
#                 Entity(model=load_model(bird_asset, use_keep=True),
#                        parent=parent_tree, position=(bx, by, bz),
#                        scale=0.1, rotation_y=random.randint(0, 360))
#             except: pass

# # --- 4. WORLD GENERATION (THE "CLEAR PATH" LOGIC) ---
# MAX_DISTANCE = 500 # Shortened for a pleasant ~1 min walk

# def get_path_x(z):
#     return math.sin(z / 70) * 12 # Wider, lazier curves

# for z in range(0, MAX_DISTANCE + 200, 20): 
#     curr_x = get_path_x(z)
    
#     # PATH: 14 units wide for a very comfortable walk
#     Entity(model='plane', scale=(14, 1, 20.5), position=(curr_x, 0.01, z), texture=path_tex)
    
#     # Reduced density (only 15 items per segment) to keep it spacious
#     for _ in range(15): 
#         side = random.choice([-1, 1])
        
#         # IMPORTANT: Minimum distance is now 25. 
#         # This keeps the path totally clear even when it curves.
#         dist_from_path = random.uniform(25, 130) 
#         spawn_x = curr_x + (side * dist_from_path)
#         spawn_pos = (spawn_x, -0.5, z) 
        
#         rand_val = random.random()
#         item = None
        
#         if rand_val < 0.4: # FLOWERS (Scattered)
#             item = Entity(model=flower_bed_model, position=spawn_pos, scale=random.uniform(2.5, 4.0), rotation_y=random.randint(0, 360))
#         elif rand_val < 0.8: # BUSHES
#             item = Entity(model=random.choice(bush_models), position=spawn_pos, scale=random.uniform(2.0, 3.5), rotation_y=random.randint(0, 360))
#         else: # TREES (Original Proportions)
#             # Setting scale to a single number keeps the height and width 1:1
#             t_scale = random.uniform(2.5, 4.0) 
#             item = Entity(
#                 model=tree_model, 
#                 position=(spawn_x, -0.5, z), 
#                 scale=t_scale, # This uses the original height/width ratio
#                 rotation_y=random.randint(0, 360)
#             )
#             spawn_birds(item)
        
#         if item:
#             item.enabled = False 
#             spawned_items.append(item)

# # --- 5. WORLD END & PLAYER ---
# gate_pos = (get_path_x(MAX_DISTANCE), 0, MAX_DISTANCE)
# gate_container = Entity(position=gate_pos)
# my_gate_model = Entity(model='assets/gate/scene.gltf', parent=gate_container, scale=6)
# gate_blocker = Entity(model='cube', scale=(40, 20, 1), position=(gate_pos[0], 5, gate_pos[2]), color=color.clear, collider='box')

# player = FirstPersonController(y=4, speed=6, position=(0, 4, -30), height=2.5) 
# player.cursor.visible = False

# # --- 6. PUZZLE LOGIC (Existing Match-3) ---
# icon_textures = ['assets/icons/flower.png', 'assets/icons/leaf.png', 'assets/icons/sunflower.png']
# puzzle_items = icon_textures * 2
# random.shuffle(puzzle_items)
# memory_ui = Entity(enabled=False, parent=camera.ui)
# puzzle_panel = Entity(parent=memory_ui, model='quad', scale=(0.8, 0.6), color=color.black66, position=(0,0,1))
# title_text = Text(parent=memory_ui, text="Match the Nature Spirits", origin=(0,0), y=0.25, scale=1.5)
# buttons = []
# selected = []
# found = 0

# def reset_buttons():
#     for b in buttons:
#         if not b.is_matched:
#             b.icon_entity.enabled = False
#             b.color = color.azure
#     selected.clear()

# def check_match(b):
#     global found
#     if b in selected or b.is_matched or len(selected) >= 2: return
#     b.icon_entity.enabled = True
#     b.color = color.gray
#     selected.append(b)
#     if len(selected) == 2:
#         if selected[0].val == selected[1].val:
#             for s in selected:
#                 s.is_matched = True
#                 s.animate_color(color.rgb(144, 238, 144), duration=0.3) 
#             found += 1
#             selected.clear()
#             if found == 3: complete_puzzle()
#         else: invoke(reset_buttons, delay=0.8)

# def complete_puzzle():
#     puzzle_panel.animate_rotation_y(180, duration=0.8, curve=curve.in_out_quad)
#     for b in buttons: b.animate_scale(0, duration=0.3)
#     invoke(setattr, title_text, 'text', "CONGRATULATIONS", delay=0.4)
#     invoke(setattr, title_text, 'color', color.gold, delay=0.4)
#     invoke(setattr, title_text, 'scale', 2, delay=0.4)
#     invoke(memory_ui.animate_y, 1.5, duration=1.2, curve=curve.in_expo, delay=1.5)
#     invoke(gate_container.animate_y, -40, duration=7, curve=curve.in_out_expo, delay=2.5)
#     invoke(destroy, gate_blocker, delay=2.5)
#     invoke(setattr, memory_ui, 'enabled', False, delay=6)
#     invoke(setattr, player, 'enabled', True, delay=6)
#     invoke(setattr, mouse, 'locked', True, delay=6)

# for i in range(6):
#     btn = Button(parent=puzzle_panel, scale=(0.18, 0.22), x=(i % 3) * 0.25 - 0.25, y=(i // 3) * -0.3 + 0.15, color=color.azure, z=-0.01)
#     btn.val = puzzle_items[i]
#     btn.icon_entity = Entity(parent=btn, model='quad', texture=btn.val, scale=0.7, z=-0.02, enabled=False)
#     btn.is_matched = False
#     btn.on_click = Func(check_match, btn)
#     buttons.append(btn)

# # --- 7. OPTIMIZATION & UPDATE ---
# def update():
#     # Only render items nearby to keep it smooth
#     for item in spawned_items:
#         dist = distance_xz(player.position, item.position)
#         item.enabled = (dist < 300)

#     dist_to_gate = distance(player.position, gate_container.position)
#     if dist_to_gate < 12 and gate_container.y >= 0:
#         if not memory_ui.enabled:
#             memory_ui.enabled = True
#             player.enabled = False 
#             mouse.locked = False
#             mouse.visible = True
#     else:
#         if not mouse.locked and not memory_ui.enabled:
#             mouse.locked = True
#             mouse.visible = False

# def input(key):
#     if key == 'escape': application.quit()

# app.run()

#20/1/25--better

# from ursina import *
# from ursina.prefabs.first_person_controller import FirstPersonController
# import random
# import math
# import time

# # --- 0. INITIALIZE ---
# random.seed(time.time())
# app = Ursina()

# # --- 1. ATMOSPHERE (Disney Magical Style) ---
# window.fps_counter.enabled = False 
# scene.fog_color = color.rgb(230, 240, 250)
# scene.fog_density = (150, 1000)
# sky = Sky(color=color.rgb(160, 210, 255))
# sun = DirectionalLight()
# sun.look_at(Vec3(1, -1, 1))

# # --- 2. ASSETS & UI ---
# path_tex = 'assets/Ground086_1K-JPG_Color.jpg'
# flower_bed_model = 'assets/nature/flower_bed/scene.gltf'
# bush_models = ['assets/nature/bush2/scene.gltf', 'assets/nature/bush3/scene.gltf']
# tree_model = 'assets/nature/scene.gltf'
# bird_asset = 'assets/bird/scene.gltf'

# chapters = ["Chapter 1: The Awakening", "Chapter 2: Whispers of the Woods", "Chapter 3: The Golden Gate"]
# chapter_text = Text(text="", origin=(0,0), y=0.35, scale=2, color=color.gold, background=True)

# # --- 3. MAGIC SYSTEMS (Particles & Sway) ---
# spawned_items = []
# particles = []

# def create_magic_particle(pos):
#     # Floating golden stars/notes
#     p = Entity(model='sphere', color=color.gold, scale=0.15, position=pos)
#     p.start_y = pos[1]
#     p.offset = random.uniform(0, 10)
#     particles.append(p)

# def create_falling_leaf():
#     # Drifting leaves from sky
#     leaf = Entity(model='quad', color=color.hex('#456e3a'), 
#                   position=(random.uniform(-100, 100), 25, random.uniform(0, 600)),
#                   scale=0.15, rotation=(random.randint(0,360), random.randint(0,360), random.randint(0,360)))
#     leaf.speed = random.uniform(2, 4)
#     particles.append(leaf)

# # --- 4. WORLD GENERATION ---
# MAX_DISTANCE = 500 

# ground = Entity(model='cube', scale=(2000, 1, 2000), position=(0, -0.5, 0), 
#                 texture='assets/Grass005_1K-JPG_Color.jpg', texture_scale=(200,200), collider='box')

# def get_path_x(z):
#     return math.sin(z / 70) * 12

# # Buffer zone: how far from the center of the path trees must stay
# # Increasing this ensures a wide, clear walking space.
# PATH_BUFFER = 18 

# for z in range(0, MAX_DISTANCE + 150, 20):
#     curr_x = get_path_x(z)
    
#     # 1. Generate the Path segment
#     Entity(model='plane', scale=(14, 1, 21), position=(curr_x, 0.01, z), texture=path_tex)
    
#     # 2. Magic path markers
#     if z % 40 == 0:
#         create_magic_particle((curr_x + random.uniform(-2, 2), 1.8, z))

#     # 3. Forest Generation (With Strict Path Clearing)
#     for _ in range(12): 
#         side = random.choice([-1, 1])
#         # We start the distance at PATH_BUFFER to ensure no tree touches the road
#         dist = random.uniform(PATH_BUFFER, 130) 
#         spawn_pos = (curr_x + (side * dist), -0.5, z)
        
#         rand_val = random.random()
#         item = None
        
#         if rand_val < 0.4:
#             item = Entity(model=flower_bed_model, position=spawn_pos, scale=random.uniform(2.5, 4.0))
#         elif rand_val < 0.8:
#             item = Entity(model=random.choice(bush_models), position=spawn_pos, scale=random.uniform(2.0, 3.5))
#         else:
#             t_scale = random.uniform(2.8, 4.2)
#             item = Entity(model=tree_model, position=spawn_pos, scale=t_scale)
        
#         if item:
#             item.start_scale = item.scale_y
#             item.sway_speed = random.uniform(0.5, 0.8) # Slower sway as requested earlier
#             item.enabled = False
#             item.rotation_y = random.randint(0, 360)
#             spawned_items.append(item)

# for _ in range(60): create_falling_leaf()

# # --- 5. THE GATE & PUZZLE ---
# gate_pos = (get_path_x(MAX_DISTANCE), 0, MAX_DISTANCE)
# gate_container = Entity(position=gate_pos)
# my_gate_model = Entity(model='assets/gate/scene.gltf', parent=gate_container, scale=6)
# gate_blocker = Entity(model='cube', scale=(40, 20, 1), position=(gate_pos[0], 5, gate_pos[2]), color=color.clear, collider='box')

# # Memory Game UI
# icon_textures = ['assets/icons/flower.png', 'assets/icons/leaf.png', 'assets/icons/sunflower.png']
# puzzle_items = icon_textures * 2
# random.shuffle(puzzle_items)
# memory_ui = Entity(enabled=False, parent=camera.ui)
# puzzle_panel = Entity(parent=memory_ui, model='quad', scale=(0.8, 0.6), color=color.black66, position=(0,0,1))
# title_text = Text(parent=memory_ui, text="Match the Nature Spirits", origin=(0,0), y=0.25, scale=1.5)
# buttons, selected, found = [], [], 0

# def check_match(b):
#     global found
#     if b in selected or b.is_matched or len(selected) >= 2: return
#     b.icon_entity.enabled = True
#     b.color = color.gray
#     selected.append(b)
#     if len(selected) == 2:
#         if selected[0].val == selected[1].val:
#             for s in selected:
#                 s.is_matched = True
#                 s.animate_color(color.rgb(144, 238, 144), duration=0.3) 
#             found += 1
#             if found == 3: complete_puzzle()
#             selected.clear()
#         else: invoke(reset_buttons, delay=0.8)

# def reset_buttons():
#     for b in buttons:
#         if not b.is_matched:
#             b.icon_entity.enabled = False
#             b.color = color.azure
#     selected.clear()

# def complete_puzzle():
#     puzzle_panel.animate_rotation_y(180, duration=0.8)
#     invoke(setattr, title_text, 'text', "PATHWAY OPENED", delay=0.4)
#     invoke(memory_ui.animate_y, 1.5, duration=1.2, delay=1.5)
#     # THE GATE SLIDING DOWN
#     invoke(gate_container.animate_y, -40, duration=8, curve=curve.in_out_expo, delay=2.5)
#     invoke(destroy, gate_blocker, delay=2.5)
#     invoke(setattr, player, 'enabled', True, delay=6)
#     invoke(setattr, mouse, 'locked', True, delay=6)

# for i in range(6):
#     btn = Button(parent=puzzle_panel, scale=(0.18, 0.22), x=(i % 3) * 0.25 - 0.25, y=(i // 3) * -0.3 + 0.15, color=color.azure)
#     btn.val = puzzle_items[i]
#     btn.icon_entity = Entity(parent=btn, model='quad', texture=btn.val, scale=0.7, z=-0.02, enabled=False)
#     btn.is_matched = False
#     btn.on_click = Func(check_match, btn)
#     buttons.append(btn)

# # --- 6. PLAYER ---
# player = FirstPersonController(y=6, speed=6, position=(0, 6, -30), height=5.0)
# #player = FirstPersonController(y=4, speed=6, position=(0, 4, -30), height=2.5)

# # --- 7. MAIN UPDATE LOOP ---
# def update():
#     t = time.time()
    
#     # 1. Slow, fading Chapter Text
#     prog = clamp(player.z / MAX_DISTANCE, 0, 1)
#     if prog < 0.3: chapter_text.text = chapters[0]
#     elif prog < 0.7: chapter_text.text = chapters[1]
#     else: chapter_text.text = chapters[2]
    
#     # Extremely subtle pulse - almost imperceptible
#     chapter_text.scale = 2 + math.sin(t * 0.5) * 0.02 
#     chapter_text.alpha = max(0, 1 - (prog * 3 % 1))

#     # 2. The "Gentle Forest" Sway
#     for item in spawned_items:
#         dist = distance_xz(player.position, item.position)
#         item.enabled = (dist < 280)
        
#         if item.enabled:
#             # We use a very slow multiplier (0.7) for a 'sleepy' forest feel
#             slow_sine = math.sin(t * 0.7 + item.x) 
            
#             # Tiny scale change (0.02) creates a "living" look without being distracting
#             item.scale_y = item.start_scale + (slow_sine * 0.02)
#             # Very slight lean
#             item.rotation_z = slow_sine * 0.8

#     # 3. Floating Particles (Slower)
#     for p in particles:
#         if p.model.name == 'sphere': 
#             # Drift slowly up and down
#             p.y = p.start_y + math.sin(t * 0.4 + p.offset) * 0.2
#         else: 
#             # Leaves drift down calmly
#             p.y -= time.dt * (p.speed * 0.5)
#             p.x += math.sin(t * 0.5 + p.z) * 0.01
#             if p.y < 0: p.y = 25

#     # 4. Gate Trigger
#     if distance_xz(player.position, gate_pos) < 12 and gate_container.y >= 0:
#         if not memory_ui.enabled:
#             memory_ui.enabled = True
#             player.enabled = False
#             mouse.locked = False
#     # 5. Gate Interaction
#     if distance_xz(player.position, gate_pos) < 12 and gate_container.y >= 0:
#         if not memory_ui.enabled:
#             memory_ui.enabled = True
#             player.enabled = False
#             mouse.locked = False
# def input(key):
#     if key == 'escape': application.quit()

# app.run()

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