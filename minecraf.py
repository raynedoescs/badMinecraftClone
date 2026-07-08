from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

# --- ground ---
ground = Entity(
    model='plane',
    position=(0, -0.01, 0),
    scale=(50, 1, 50),
    color=color.green.tint(-.2),
    texture='white_cube',
    texture_scale=(50, 50),
    collider='box'
)

# --- block prefab ---


class Voxel(Button):
    def __init__(self, position=(0, 0, 0)):
        super().__init__(
            parent=scene,
            position=position,
            model='cube',
            origin_y=0.5,
            texture='white_cube',
            color=color.white,
            highlight_color=color.lime,
            collider='box',
        )

    def input(self, key):
        if self.hovered:
            if key == 'right mouse down':
                Voxel(position=self.position + mouse.normal)
            if key == 'left mouse down':
                destroy(self)


# starting flat world, 16x16
for z in range(16):
    for x in range(16):
        Voxel(position=(x, 0, z))

player = FirstPersonController()

app.run()
