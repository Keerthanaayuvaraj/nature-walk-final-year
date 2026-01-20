from ursina import *
from ursina.shaders import lit_with_shadows_shader
import random
import time

app = Ursina()

# Load assets
cottage = Entity(model='assets/cottage/scene.gltf', position=(-2, 0, 0), scale=1.5, shader=lit_with_shadows_shader)
waterfall = Entity(model='assets/waterfall/scene.gltf', position=(3, 0, 5), scale=1.2, shader=lit_with_shadows_shader)
flower_bed = Entity(model='assets/nature/flower_bed/scene.gltf', position=(0, 0, 2), scale=2, shader=lit_with_shadows_shader)

trees = []
for i in range(8):
    pos_x = random.uniform(-15,15) + (5 if i%2==0 else -5)
    pos_z = random.uniform(-10,20)
    tree = Entity(model='assets/nature/scene.gltf', position=(pos_x, 0, pos_z), scale=random.uniform(1.5,3), shader=lit_with_shadows_shader)
    trees.append(tree)

# Ground with grass texture (use white for now)
ground = Entity(model='plane', scale=(50,1,50), texture='white_cube', color=color.green, collider='box')

# Magical fog
scene.fog_density = 0.06
scene.fog_color = color.rgba(146, 211, 199, 1)

# Disney lighting
scene.ambient_light = color.rgba(255, 240, 200, 0.4)
dir_light = DirectionalLight(shadows=True)
dir_light.rotation = (45, -45, 45)

# River with animated water texture
water_tex = load_texture('assets/water/water_flow.png')
river = Entity(
    model='quad',
    scale=(12, 3),
    position=(1, 0.1, 8),
    texture=water_tex,
    color=color.cyan,
    shader=lit_with_shadows_shader,
    double_sided=True
)

# Firefly class (fixed - no undefined shader)
class Firefly(Entity):
    def __init__(self, **kwargs):
        super().__init__(
            model='sphere',
            scale=0.03 + random.random()*0.02,
            color=color.yellow,
            position=(random.uniform(-20,20), random.uniform(3,10), random.uniform(-20,20)),
            **kwargs
        )
        self.phase_x = random.random() * 20
        self.phase_z = random.random() * 20
        self.speed = random.uniform(0.8, 1.5)

    def update(self):
        t = time.time() * self.speed
        self.x += (sin(t + self.phase_x) * 0.02)
        self.y += (sin(t * 0.7 + self.phase_x * 0.5) * 0.01)
        self.z += (cos(t + self.phase_z) * 0.02)
        self.color.a = 0.8 + sin(t * 3) * 0.2  # glow pulse

fireflies = [Firefly() for _ in range(60)]

# Camera position for end scene reveal
camera.position = (0, 4, 18)
camera.rotation_x = -10
mouse.locked = False

# Water animation
def update():
    river.texture_offset = (0, (time.time() * 0.4) % 1)
    for firefly in fireflies:
        firefly.update()

EditorCamera()  # For easy navigation during testing

app.run()
