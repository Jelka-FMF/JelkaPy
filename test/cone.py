from jelka import Jelka
from jelka.shapes import Cone
from jelka.types import Color

CONE_COLOR = Color(255, 80, 20)
BLACK = Color(0, 0, 0)


def callback(jelka: Jelka):
    cone = Cone(
        center=jelka.center_normalized,
        psi=(jelka.frame * 0.75) % 360,
        ksi=-45,
        radius=0.25,
        height=0.65,
        color=CONE_COLOR,
    )

    for light, position in jelka.positions_normalized.items():
        color = cone.color if cone.contains(position) else BLACK
        jelka.set_light(light, color)


def main():
    jelka = Jelka(60)
    jelka.run(callback)


main()
