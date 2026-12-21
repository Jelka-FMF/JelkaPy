import math

from .path import Path
from .shape import Shape
from ..types import Color, Position


class Cylinder(Shape):
    def __init__(
        self,
        center: Position | tuple[float, float, float],
        psi: float,
        ksi: float,
        radius: float,
        height: float,
        color: Color = Color(255, 255, 255),
    ):
        self.center: Position = Position(*center)
        self.psi: float = psi
        self.ksi: float = ksi
        self.radius: float = radius
        self.height: float = height
        self.color: Color = color

    def contains(self, position: Position) -> bool:
        if self.radius < 0 or self.height < 0:
            return False

        psi = math.radians(self.psi)
        ksi = math.radians(self.ksi)

        ax = math.cos(psi) * math.cos(ksi)
        ay = math.sin(psi) * math.cos(ksi)
        az = math.sin(ksi)

        dx = position.x - self.center.x
        dy = position.y - self.center.y
        dz = position.z - self.center.z

        cx = ay * dz - dy * az
        cy = az * dx - dz * ax
        cz = ax * dy - dx * ay

        axis_length_squared = ax**2 + ay**2 + az**2
        distance_from_axis_squared = (cx**2 + cy**2 + cz**2) / axis_length_squared
        distance_along_axis_squared = (ax * dx + ay * dy + az * dz) ** 2 / axis_length_squared

        return distance_from_axis_squared <= self.radius**2 and distance_along_axis_squared <= (self.height / 2) ** 2
