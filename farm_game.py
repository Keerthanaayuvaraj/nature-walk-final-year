from ursina import *

app = Ursina()

Sky(texture='farm/MorningSkyHDRI012A')

sun = DirectionalLight()
sun.look_at(Vec3(1, -1, -1))
sun.color = color.rgb(255, 244, 214)

AmbientLight(color=color.rgb(120, 120, 120))

EditorCamera()
app.run()
