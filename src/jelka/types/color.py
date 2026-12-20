import random
from collections.abc import Iterator
from dataclasses import dataclass
from typing import overload


@dataclass(frozen=True, slots=True)
class Color:
    """Represents an RGB color."""

    red: float
    green: float
    blue: float

    def __len__(self) -> int:
        return 3

    def __iter__(self) -> Iterator[float]:
        return iter((self.red, self.green, self.blue))

    @overload
    def __getitem__(self, index: int) -> float: ...

    @overload
    def __getitem__(self, index: slice) -> tuple[float, ...]: ...

    def __getitem__(self, index: int | slice) -> float | tuple[float, ...]:
        return (self.red, self.green, self.blue)[index]

    def __add__(self, other: "Color") -> "Color":
        return Color(self.red + other.red, self.green + other.green, self.blue + other.blue)

    def __sub__(self, other: "Color") -> "Color":
        return Color(self.red - other.red, self.green - other.green, self.blue - other.blue)

    def __mul__(self, other: "Color | int | float") -> "Color":
        if isinstance(other, Color):
            return Color(self.red * other.red, self.green * other.green, self.blue * other.blue)
        elif isinstance(other, (int, float)):
            return Color(self.red * other, self.green * other, self.blue * other)

        raise TypeError(f"Unsupported operand type(s) for *: 'Color' and '{type(other).__name__}'")

    def __rmul__(self, other: "Color | int | float") -> "Color":
        return self * other

    def __truediv__(self, other: "Color | int | float") -> "Color":
        if isinstance(other, Color):
            return Color(self.red / other.red, self.green / other.green, self.blue / other.blue)
        elif isinstance(other, (int, float)):
            return Color(self.red / other, self.green / other, self.blue / other)

        raise TypeError(f"Unsupported operand type(s) for /: 'Color' and '{type(other).__name__}'")

    def __str__(self) -> str:
        return f"Color({self.red}, {self.green}, {self.blue})"

    def __repr__(self) -> str:
        return f"Color({self.red}, {self.green}, {self.blue})"

    def to_tuple(self) -> tuple[float, float, float]:
        """Returns the color as a tuple of floats."""
        return self.red, self.green, self.blue

    def to_list(self) -> list[float]:
        """Returns the color as a list of floats."""
        return [self.red, self.green, self.blue]

    def to_write(self) -> tuple[int, int, int]:
        """Returns the color in a format for the data writer."""

        def round_clamp(value: float) -> int:
            return max(0, min(255, round(value)))

        return round_clamp(self.red), round_clamp(self.green), round_clamp(self.blue)

    def vivid(self):
        """Returns a vivid version of the color."""

        minimal = min(self.red, self.green, self.blue)

        # Remove the smallest component to make the color more vibrant
        if self.red == minimal:
            return Color(0, self.green, self.blue)
        elif self.green == minimal:
            return Color(self.red, 0, self.blue)
        elif self.blue == minimal:
            return Color(self.red, self.green, 0)

        return self

    @staticmethod
    def random() -> "Color":
        """Returns a random color."""
        return Color(random.uniform(0, 255), random.uniform(0, 255), random.uniform(0, 255))
