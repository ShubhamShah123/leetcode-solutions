"""
17. 149 Max Points on a Line
https://leetcode.com/problems/149-max-points-on-a-line/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401
import math

class Solution:
	def solve(self, points):
		# ------ BRUTE FORCE ------------
		n = len(points)
		# if n == 1: return 1
		# result = 0
		# # P1 (x1, y1)
		# count = 0
		# for i in range(n):
		# 	# P2 (x2, y2)
		# 	for j in range(i+1, n):
		# 		count = 2
		# 		dx = points[j][0] - points[i][0]
		# 		dy = points[j][1] - points[i][1]

		# 		# Slope = dy / dx
		# 		for k in range(n):
		# 			if k != i and k != j:
		# 				dx_ = points[k][0] - points[i][0]
		# 				dy_ = points[k][1] - points[i][1]

		# 				if dy * dx_ == dy_ * dx:
		# 					count += 1
		# 		result = max(result, count)
		# return result

		# ----- Atan2 Appraoch ----------
		# result = 0
		# for i in range(n):
		# 	mp = {}
		# 	for j in range(n):
		# 		if i == j:
		# 			continue

		# 		dy = points[j][1] - points[i][1]
		# 		dx = points[j][0] - points[i][0]
								
		# 		theta =  math.degrees(math.atan2(dy,dx))
		# 		mp[theta] = mp.get(theta, 0) + 1
		# 	result = max(result, max(mp.values(), default=0) + 1)
			
		# return result

		result = 0
		for i in range(n):
			mp = {}
			for j in range(n):
				if i == j:
					continue

				dy = points[j][1] - points[i][1]
				dx = points[j][0] - points[i][0]
								
				gcd = math.gcd(dy, dx)

				dy //= gcd
				dx //= gcd

				if dx < 0:
					dx, dy = -dx, -dy

				slope = (dy, dx)
				mp[slope] = mp.get(slope, 0) + 1

			result = max(result, max(mp.values(), default=0) + 1)

		return result

if __name__ == "__main__":
	s = Solution()

	# (input, expected) pairs, include edge cases
	tests = [
		# Minimum input
		([[1, 1]], 1),
		([[1, 1], [2, 2]], 2),

		# All points collinear
		([[1, 1], [2, 2], [3, 3], [4, 4]], 4),
		([[-2, -2], [-1, -1], [0, 0], [1, 1], [2, 2]], 5),

		# Horizontal lines
		([[1, 3], [2, 3], [3, 3], [4, 3]], 4),
		([[-3, 0], [-1, 0], [2, 0], [5, 0]], 4),

		# Vertical lines
		([[2, 1], [2, 2], [2, 3], [2, 4]], 4),
		([[-5, -2], [-5, 0], [-5, 3], [-5, 8]], 4),

		# Negative slopes
		([[1, 5], [2, 4], [3, 3], [4, 2]], 4),
		([[-2, 4], [-1, 2], [0, 0], [1, -2]], 4),

		# Fractional slopes
		([[0, 0], [2, 1], [4, 2], [6, 3]], 4),
		([[0, 0], [2, 3], [4, 6], [6, 9]], 4),

		# Mixed slopes / outliers
		([[1, 1], [2, 2], [3, 3], [4, 4], [2, 5]], 4),
		([[1, 1], [2, 2], [3, 3], [4, 5], [5, 1]], 3),
		([[0, 0], [1, 1], [2, 2], [0, 3], [0, 4]], 3),

		# Multiple lines with equal maximum counts
		([[0, 0], [1, 1], [2, 2], [0, 1], [1, 2], [2, 3]], 3),

		# No three points collinear
		([[0, 0], [1, 2], [2, 1], [3, 4]], 2),

		# Negative coordinates
		([[-4, -2], [-2, -1], [0, 0], [2, 1], [4, 2]], 5),

		# Large coordinate boundaries
		([[-10000, -10000], [-5000, -5000], [0, 0],
		[5000, 5000], [10000, 10000]], 5),

		# Large coordinates with vertical line
		([[10000, -10000], [10000, -5000], [10000, 0],
		[10000, 5000], [10000, 10000]], 5),

		# All points have different slopes from a given anchor
		([[0, 0], [1, 2], [2, 5], [3, 9], [4, 14]], 2),
	]

	for i, (args, expected) in enumerate(tests, 1):
		result = s.solve(args)
		status = "PASS" if result == expected else "FAIL"
		print(f"Test {i}: {status} | got={result} expected={expected}")
		
