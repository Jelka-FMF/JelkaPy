from jelka import Jelka
from jelka.shapes import Cylinder
from jelka.types import Color

CYLINDER_COLOR = Color(0, 180, 255)
BLACK = Color(0, 0, 0)


def callback(jelka: Jelka):
    cylinder = Cylinder(
        center=jelka.center_normalized,
        psi=(jelka.frame * 0.75) % 360,
        ksi=45,
        radius=0.1,  # jelka.frame * 0.0025,
        height=0.5,  # jelka.frame * 0.0025,
    )

    for light, position in jelka.positions_normalized.items():
        color = CYLINDER_COLOR if cylinder.contains(position) else BLACK
        jelka.set_light(light, color)


def main():
    jelka = Jelka(60)
    jelka.run(callback)


main()
