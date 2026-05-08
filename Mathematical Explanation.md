# Optimal Patrol Path Around Machines 

## 1 - (a) Transforming Rectangles into Points

The patrol path must enclose every rectangle entirely. A path encloses a rectangle if and only if it encloses every one of its corners (since the rectangle is convex). Therefore, finding the shortest valid patrol path reduces to:

Find the shortest simple closed polygon that encloses the set of all points of the rectangle corners.

This is then the **minimum-perimeter enclosing polygon** problem on a point set.

---

## 1 - (b) Why the Convex Hull Is Optimal

A convex hull is the smallest convex shape (polygon) that completely encloses a given set of points, acting like a tight rubber band stretched around them. 

1. **Any valid path must enclose all corners.** Because each rectangle lies strictly inside or on the path.

2. **The shortest enclosing polygon of a point set is convex.** If the path has any reflex vertex, we can shortcut through that vertex to shorten the path while still enclosing all points (basically skip that vertex to another point that encloses that point). Repeatedly straightening reflex angles yields a convex polygon.

3. **The smallest convex enclosing polygon is the convex hull.** Among all convex polygons that contain the point set, the convex hull has the minimum perimeter.

Therefore the boundary of the convex hull of all rectangle corners is both valid (all corners are on or inside the hull) and optimal (shortest possible enclosing path).

---

## 1 - (c)  Andrew's Monotone Chain Algorithm

### Overview

Andrew's monotone chain computes the convex hull of $M$ points in $O(M \log M)$ time by:

1. **Sorting** the points by $x$, then by $y$ for ties.
2. Building a **lower hull** (left to right).
3. Building an **upper hull** (right to left).
4. Concatenating both halves.

### Cross Product / Orientation Test

Given three points $O$, $A$, $B$, define:

$$
\text{cross}(O, A, B) = (A_x - O_x)(B_y - O_y) - (A_y - O_y)(B_x - O_x)
$$

| Value | Meaning |
|-------|---------|
| $> 0$ | $O \to A \to B$ is a **counter-clockwise** (left) turn |
| $= 0$ | $O$, $A$, $B$ are **collinear** |
| $< 0$ | $O \to A \to B$ is a **clockwise** (right) turn |

### Why Sorting Is Needed

Sorting ensures points are processed in a consistent sweep direction. Without it, the "lower/upper" decomposition has no meaning and the monotone-chain invariant cannot be maintained.

### Building the Hull

For the **lower hull**, process points left to right. Maintain a stack. Before pushing point $P$:

- While the stack has $\ge 2$ points and the last three points (second-to-last, last, $P$) do
  **not** make a left turn (i.e., $\text{cross} \le 0$), pop the top of the stack.
- Push $P$.

The condition $\text{cross} \le 0$ removes collinear points; using $< 0$ would keep them.

The **upper hull** is built identically but iterating right to left.

The final hull is the lower hull followed by the upper hull (without repeated endpoints).

### Time Complexity

- Sorting $M = 4N$ points: $O(M \log M) = O(N \log N)$.
- Building both hulls: each point is pushed and popped at most once → $O(M) = O(N)$.
- **Overall: $O(N \log N)$.**

---

## 4. Formulas Summary

### Cross product (orientation test)

$$
\text{cross}(O, A, B) = (A_x - O_x)(B_y - O_y) - (A_y - O_y)(B_x - O_x)
$$

### Euclidean distance

$$
d(P, Q) = \sqrt{(Q_x - P_x)^2 + (Q_y - P_y)^2}
$$

### Perimeter of the convex hull

Let the hull vertices in order be $H_0, H_1, \ldots, H_{k-1}$. Then:

$$
\text{perimeter} = \sum_{i=0}^{k-1} d(H_i,\; H_{(i+1) \bmod k})
$$

---

## 5. Edge Cases

| Situation | Handling |
|-----------|----------|
| $N = 1$ (single rectangle) | Hull is the rectangle itself; perimeter = $2(w + h)$ |
| All rectangles collinear | Hull degenerates to a line segment; perimeter = $2 \times \text{length}$ |
| Duplicate corner points | Sorting + the $\le 0$ cross-product condition naturally deduplicates them |
