from .path import Path
from .shape import Shape
from ..types import Color, Position


class Sphere(Shape):
    def __init__(
        self,
        center: Position | tuple[float, float, float],
        radius: float,
        color: Color = Color(255, 192, 203),
    ):
        self.center: Position = Position(*center)
        self.radius: float = radius
        self.color: Color = color

        self.path = Path()
        self.path.add_position(self.center, 0.01)

    def is_inside(self, position: Position) -> bool:
        if self.radius < 0:
            return False
        dx = self.center.x - position.x
        dy = self.center.y - position.y
        dz = self.center.z - position.z
        return dx * dx + dy * dy + dz * dz <= self.radius * self.radius

    def update_position(self, time: float):
        self.center = self.path.current_position(time)
