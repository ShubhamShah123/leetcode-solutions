# 17. 149 Max Points on a Line

**Difficulty:** Hard | **Topic:** Array, Hash Map, Geometry | **Link:** [LeetCode](https://leetcode.com/problems/max-points-on-a-line/)

## Problem

Given an array of points where `points[i] = [xᵢ, yᵢ]` represents a point on a 2D plane, return the maximum number of points that lie on the same straight line.

**Constraints:**
- `1 <= points.length <= 300`
- `points[i].length == 2`
- `-10⁴ <= xᵢ, yᵢ <= 10⁴`
- All points are unique.

## My Approach

### 1. First thought (Brute Force)

My initial idea was to use three nested loops to check every possible pair of points and count how many remaining points lie on the same line.

1. Pick two points, `P1` and `P2`, to define a line.
2. Calculate the differences:
   - `dx = x2 - x1`
   - `dy = y2 - y1`
3. Iterate through every other point `P3` and calculate its differences relative to `P1`:
   - `dx_ = x3 - x1`
   - `dy_ = y3 - y1`
4. Check whether the three points are collinear using the cross-product equation:

   `dy * dx_ == dy_ * dx`

   This is equivalent to checking whether the slopes are equal, without performing division.
5. Count the points satisfying the condition and update the maximum.

**Why cross multiplication?**

Using the slope formula `dy / dx` introduces division-by-zero issues for vertical lines. Cross multiplication avoids division entirely and handles vertical and horizontal lines naturally.

**Complexity:**
- **Time:** O(N³) — two loops select a pair of points, and the third loop checks all remaining points.
- **Space:** O(1) — only a few variables are needed.

### 2. Why it's not enough / what I noticed

The brute-force approach repeatedly checks every point against every possible pair of points.

Since the maximum number of points is 300, an O(N³) solution performs approximately O(N³) operations, which is unnecessarily expensive.

I noticed that instead of repeatedly checking whether points belong to a particular line, I could fix one point as an anchor and group all other points based on their slopes relative to that anchor.

This eliminates the third nested loop.

I also explored calculating angles using `atan2(dy, dx)`:

- It handles vertical and horizontal lines without division-by-zero errors.
- Points sharing the same direction from an anchor produce the same angle.
- A hashmap can count how many points share each angle.

However, floating-point representations are not ideal for exact geometric comparisons. I therefore moved to GCD-based slope normalization.

### 3. Optimized idea

**Approach A: Anchor Point + Angle HashMap (`atan2`)**

For every point, treat it as an anchor and calculate the angle between it and every other point.

1. Pick an anchor point `P1`.
2. Create an empty hashmap.
3. Iterate through every other point `P2`.
4. Calculate `dx` and `dy`.
5. Calculate the angle using:

   `theta = math.degrees(math.atan2(dy, dx))`

6. Use the angle as the hashmap key and increment its frequency.
7. The maximum frequency represents the maximum number of other points sharing a line with the anchor.
8. Add 1 for the anchor itself and update the global maximum.
9. Repeat for every anchor.

**Why does this work?**

Points on the same line through an anchor share the same direction or opposite direction. `atan2` distinguishes opposite directions, so the angle alone needs to be treated carefully.

For example, slopes of 1 in opposite directions produce angles of 45° and -135°. These represent the same geometric line but different angles.

Therefore, the angle-based implementation as originally written can undercount points when the anchor lies between other points.

It is useful for understanding the grouping concept, but it needs additional normalization to be fully correct.

**Complexity:**
- **Time:** O(N²) expected.
- **Space:** O(N) for the hashmap.

---

**Approach B: Anchor Point + GCD-Normalized Slope HashMap (Final Approach)**

This approach uses the same anchor-point idea but represents slopes using integer pairs instead of floating-point angles.

**Step 1: Fix an anchor point**

Iterate through every point using the outer loop. Treat the current point as the anchor.

**Step 2: Calculate direction differences**

For every other point, calculate:

- `dx = x2 - x1`
- `dy = y2 - y1`

These differences represent the direction from the anchor to the current point.

**Step 3: Normalize using GCD**

Different direction pairs can represent the same slope.

For example:

- `(dx, dy) = (2, 2)`
- `(dx, dy) = (4, 4)`
- `(dx, dy) = (6, 6)`

All represent a slope of 1.

To make them identical hashmap keys, divide both values by their greatest common divisor:

`g = math.gcd(dy, dx)`

`dy //= g`

`dx //= g`

All three become `(1, 1)`.

**Step 4: Standardize the sign**

The same line can produce opposite direction pairs.

For example:

- `(dx, dy) = (2, 2)` gives `(1, 1)`.
- `(dx, dy) = (-2, -2)` gives `(-1, -1)`.

These represent the same geometric line.

To standardize the representation, ensure `dx` is always non-negative:

```python
if dx < 0:
    dx, dy = -dx, -dy
```

**Step 5: Store normalized slopes**

Use `(dy, dx)` as the hashmap key:

```python
slope = (dy, dx)
mp[slope] = mp.get(slope, 0) + 1
```

Now all points on the same line through the anchor share the same key.

This also handles:
- Vertical lines: `(1, 0)`
- Horizontal lines: `(0, 1)`
- Positive slopes: `(1, 1)`
- Negative slopes: `(-1, 1)`

**Step 6: Update the maximum**

The hashmap counts other points, excluding the anchor.

Therefore:

```python
result = max(result, max(mp.values(), default=0) + 1)
```

The `+1` accounts for the anchor point.

Repeat for every anchor to obtain the maximum number of collinear points.

**Complexity:**
- **Time:** O(N² log C), where C is the maximum absolute coordinate difference. Each pair requires a GCD calculation.
- **Space:** O(N) for the hashmap associated with the current anchor.

## Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Brute Force (Cross Product) | O(N³) | O(1) |
| Angle HashMap (`atan2`) | O(N²) expected | O(N) |
| GCD-Normalized Slope HashMap | O(N² log C) | O(N) |

## Edge Cases

- **Single point:** Return 1.
- **Two points:** Return 2 because any two distinct points define a line.
- **All points collinear:** Every point should be counted.
- **Vertical lines:** `dx = 0`; must not cause division-by-zero errors.
- **Horizontal lines:** `dy = 0`; all points should share the same normalized slope.
- **Negative slopes:** Ensure consistent sign normalization.
- **Negative coordinates:** Differences must be calculated correctly regardless of coordinate signs.
- **Opposite directions:** Points on either side of the anchor must be grouped under the same normalized slope.
- **Fractional slopes:** Different representations of the same slope must map to the same key.
- **No three points collinear:** The answer should be 2 when at least two points exist.
- **Large coordinates:** Verify that coordinate differences and cross-products are handled correctly.

## Takeaways

1. **Anchor + HashMap pattern:** Fixing one element and grouping the remaining elements by a property can eliminate an extra nested loop and reduce O(N³) to O(N²).

2. **GCD normalization:** When working with ratios or fractions, normalize numerator and denominator to create consistent hashmap keys.

3. **Avoid floating-point comparisons:** Integer representations are generally more reliable for exact geometric comparisons.

4. **Canonical representation:** Equivalent mathematical values can have different representations. Standardizing signs ensures they map to the same key.

5. **Cross multiplication:** Comparing slopes through cross multiplication avoids division and handles vertical lines.

6. **Geometry + HashMap:** Geometric problems can often be transformed into frequency-counting problems by identifying an appropriate representation of the relationship between points.