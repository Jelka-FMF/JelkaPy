from abc import ABC, abstractmethod

from ..types import Color, Position


class Shape(ABC):
    """Base class for all shapes."""

    color: Color = Color(0, 0, 0)
    """Color of the shape."""

    @abstractmethod
    def contains(self, position: Position) -> bool:
        """Returns whether the shape contains the given (normalized) position."""
        raise NotImplementedError

    def sample(self, position: Position) -> Color | None:
        """Returns the color of the shape at the given (normalized) position."""
        if self.contains(position):
            return self.color
        return None

    def update(self, time: float) -> None:
        "Updates the state of the shape based on the given time."
        # Subclasses of shapes can implement their own update logic if needed
        return None
