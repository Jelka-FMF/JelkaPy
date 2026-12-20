from collections.abc import Iterable

from .types import AABB, Position


def length(position: Position | tuple[float, float, float]) -> float:
    """Calculates an absolute value of a point."""
    return Position(*position).magnitude()


def distance(p1: Position | tuple[float, float, float], p2: Position | tuple[float, float, float]) -> float:
    """Calculates a distance between two points."""
    return (Position(*p1) - Position(*p2)).magnitude()


def bounds(positions: Iterable[Position]) -> AABB:
    """Calculates a bounding box of positions."""
    positions = tuple(positions)
    min_x = min(pos.x for pos in positions)
    min_y = min(pos.y for pos in positions)
    min_z = min(pos.z for pos in positions)
    max_x = max(pos.x for pos in positions)
    max_y = max(pos.y for pos in positions)
    max_z = max(pos.z for pos in positions)
    return AABB(min_x, min_y, min_z, max_x, max_y, max_z)
