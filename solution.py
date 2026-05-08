"""
Optimal Patrol Path Around Machines
====================================
Given N axis-aligned rectangles, outputs the length of the shortest simple closed
path that encloses all rectangles without passing through their interiors.

Time complexity: O(N log N)
"""

import math
import sys
from typing import List, Tuple

Point = Tuple[float, float]


def cross(o: Point, a: Point, b: Point) -> float:
    """
    2-D cross product of vectors OA and OB.

    cross(O, A, B) = (A.x - O.x)(B.y - O.y) - (A.y - O.y)(B.x - O.x)

    > 0  counter-clockwise (left turn)
    = 0  collinear
    < 0  clockwise (right turn)
    """
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def distance(p: Point, q: Point) -> float:
    """Euclidean distance between two points."""
    dx = q[0] - p[0]
    dy = q[1] - p[1]
    return math.sqrt(dx * dx + dy * dy)


def convex_hull(points: List[Point]) -> List[Point]:
    """
    Andrew's monotone chain algorithm.

    Returns the vertices of the convex hull in counter-clockwise order.
    Collinear points on the hull boundary are excluded (strict left turns only).

    Time complexity: O(M log M) where M = len(points).
    """
    points = sorted(set(points))  # deduplicate and sort lexicographically
    m = len(points)

    if m <= 1:
        return points

    # Build lower hull (left to right)
    lower: List[Point] = []
    for p in points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    # Build upper hull (right to left)
    upper: List[Point] = []
    for p in reversed(points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    # Remove the last point of each half (it is the first of the other half)
    return lower[:-1] + upper[:-1]


def hull_perimeter(hull: List[Point]) -> float:
    """
    Sum of Euclidean distances along the convex hull polygon.

    perimeter = sum of d(H_i, H_{(i+1) mod k}) for i = 0..k-1
    """
    k = len(hull)
    if k <= 1:
        return 0.0
    total = 0.0
    for i in range(k):
        total += distance(hull[i], hull[(i + 1) % k])
    return total


def rectangle_corners(x1: float, y1: float, x2: float, y2: float) -> List[Point]:
    """Return the four corners of an axis-aligned rectangle."""
    return [
        (x1, y1),
        (x2, y1),
        (x1, y2),
        (x2, y2),
    ]


def solve(input_data: str) -> float:
    tokens = input_data.split()
    idx = 0
    n = int(tokens[idx]); idx += 1

    points: List[Point] = []
    for _ in range(n):
        x1 = float(tokens[idx]); idx += 1
        y1 = float(tokens[idx]); idx += 1
        x2 = float(tokens[idx]); idx += 1
        y2 = float(tokens[idx]); idx += 1
        points.extend(rectangle_corners(x1, y1, x2, y2))

    hull = convex_hull(points)
    return hull_perimeter(hull)


def main() -> None:
    data = sys.stdin.read()
    result = solve(data)
    print(f"{result:.9f}")


if __name__ == "__main__":
    main()
