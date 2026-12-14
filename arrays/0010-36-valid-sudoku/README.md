# 10. 36 Valid Sudoku

**Difficulty:** Medium | **Topic:** Array, Hash Map, Sets | **Link:** [LeetCode](https://leetcode.com/problems/valid-sudoku/)

## Problem
Determine whether a partially filled 9×9 Sudoku board is valid. Only filled cells need to be checked.

**Constraints:**
- Board dimensions are always 9×9.
- Each cell contains a digit from `"1"` to `"9"` or `"."`.
- No repeated digit is allowed in the same row, column, or 3×3 sub-box.
- The board does not necessarily need to be solvable.

## My Approach

1. **First thought (brute force):**
   - Create a hashmap where each filled cell is a key containing `(number, row_index, col_index)`.
   - Store the other numbers found in its corresponding row, column, and 3×3 box as values.
   - During validation, check whether the original number exists in the collected values.
   - Initially used lists, then considered sets to eliminate duplicate entries and improve lookup efficiency.

2. **Why it's not enough / what I noticed:**
   - Scanning the entire row, column, and box for every filled cell results in O(N³) time complexity.
   - Storing all the surrounding numbers for every cell also requires O(N³) auxiliary space.
   - Realized that repeatedly scanning the same rows, columns, and boxes was unnecessary.
   - Instead of storing information for every individual cell, I could maintain sets for each row, column, and 3×3 box.

3. **Optimized idea:**
   - Initialize three collections of sets:
     - `rows`: Tracks numbers already encountered in each row.
     - `cols`: Tracks numbers already encountered in each column.
     - `boxes`: Tracks numbers already encountered in each 3×3 box.
   - Traverse the board using nested loops (row first, then column).
   - Skip empty cells (`"."`).
   - Calculate the corresponding box index using:

     `box_index = (r // 3) * 3 + (c // 3)`

   - Before inserting the current number, check whether it already exists in its row, column, or box.
   - If it exists in any of the three sets, return `False`.
   - Otherwise, add the number to all three sets.
   - If the entire board is traversed without finding a duplicate, return `True`.

## Complexity
- **Time:** O(N²) — Each cell is visited exactly once. Set membership checks and insertions take O(1) average time.
- **Space:** O(N²) — Three collections of sets store previously encountered numbers. For a fixed 9×9 Sudoku board, both time and auxiliary space are O(1).

## Edge Cases
- Completely empty Sudoku board → Valid (`True`).
- Single filled cell → Valid (`True`).
- Duplicate number in the same row → Invalid (`False`).
- Duplicate number in the same column → Invalid (`False`).
- Duplicate number in the same 3×3 box, even if in different rows and columns → Invalid (`False`).
- Same number appearing in different rows, columns, and boxes → Valid (`True`).
- Fully populated board with no duplicates → Valid (`True`).

## Takeaways
- **Hash Sets:** Useful for tracking previously encountered elements and detecting duplicates efficiently.
- **Space-Time Tradeoff:** Maintaining additional data structures can eliminate repeated scanning.
- **Matrix Traversal:** Traverse a 2D matrix row by row using nested loops.
- **Coordinate Mapping:** Integer division (`//`) helps map individual cells to their corresponding 3×3 sub-box.
- **Optimization Pattern:** Instead of repeatedly searching for duplicates, maintain state as you traverse the data.
- **Validate Before Inserting:** Always check whether an element already exists before adding it to the tracking sets.