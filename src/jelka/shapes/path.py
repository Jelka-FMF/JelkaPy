import math

from ..types import Position


class Path:
    """A path is a sequence of positions that the shape should move through."""

    def __init__(self):
        self.positions: list[Position] = []
        self.durations: list[float] = []
        self.loop = True

    def add_position(self, position: Position | tuple[float, float, float], time: float):
        """Adds a position to the path."""

        self.positions.append(Position(*position))
        self.durations.append(time)

    def current_position(self, time: float) -> Position:
        """Returns the current position on the path at the given time."""

        total = 0
        for i in range(len(self.durations)):
            total += self.durations[i]

        if self.loop:
            time = time - math.floor(time / total) * total

        for i in range(len(self.durations)):
            if time <= self.durations[i]:
                # Linear interpolation between this and next position component-wise
                t = time / self.durations[i]
                if i == len(self.positions) - 1:
                    return self.positions[i]
                start = self.positions[i]
                end = self.positions[i + 1]
                return Position(
                    start.x + t * (end.x - start.x),
                    start.y + t * (end.y - start.y),
                    start.z + t * (end.z - start.z),
                )
            time -= self.durations[i]

        return self.positions[-1]
