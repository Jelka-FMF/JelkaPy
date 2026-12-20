from collections.abc import Iterator
from dataclasses import dataclass
from typing import overload


@dataclass(frozen=True, slots=True)
class Position:
    """Represents a position in 3D space."""

    x: float
    y: float
    z: float

    def __len__(self) -> int:
        return 3

    def __iter__(self) -> Iterator[float]:
        return iter((self.x, self.y, self.z))

    @overload
    def __getitem__(self, index: int) -> float: ...

    @overload
    def __getitem__(self, index: slice) -> tuple[float, ...]: ...

    def __getitem__(self, index: int | slice) -> float | tuple[float, ...]:
        return (self.x, self.y, self.z)[index]

    def __add__(self, other: "Position") -> "Position":
        return Position(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other: "Position") -> "Position":
        return Position(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar: float) -> "Position":
        return Position(self.x * scalar, self.y * scalar, self.z * scalar)

    def __rmul__(self, scalar: float) -> "Position":
        return self * scalar

    def __truediv__(self, scalar: float) -> "Position":
        return Position(self.x / scalar, self.y / scalar, self.z / scalar)

    def __str__(self) -> str:
        return f"Position({self.x}, {self.y}, {self.z})"

    def __repr__(self) -> str:
        return f"Position({self.x}, {self.y}, {self.z})"

    def dot(self, other: "Position") -> float:
        """Calculates the dot product of two positions."""
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other: "Position") -> "Position":
        """Calculates the cross product of two positions."""
        return Position(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x,
        )

    def magnitude(self) -> float:
        """Calculates the magnitude of the position."""
        return (self.x**2 + self.y**2 + self.z**2) ** 0.5

    def normalize(self) -> "Position":
        """Returns the normalized position."""
        mag = self.magnitude()
        return self / mag if mag != 0 else self
