#!/usr/bin/env python3
"""
Scaffold a new LeetCode problem folder.

Usage (run from the repo root):
    python new_problem.py 1 "Two Sum" arrays -d Easy -t "Array, Hash Map"

Creates:
    arrays/0001-two-sum/README.md
    arrays/0001-two-sum/solution.py

and appends a row to the progress table in the root README.md (if present).
"""
import argparse
import re
from pathlib import Path

README_TEMPLATE = """# {number}. {title}

**Difficulty:** {difficulty} | **Topic:** {topics} | **Link:** [LeetCode](https://leetcode.com/problems/{slug}/)

## Problem
<!-- Paraphrase the statement and list the constraints. -->

## My Approach
1. **First thought (brute force):**
2. **Why it's not enough / what I noticed:**
3. **Optimized idea:**

## Complexity
- **Time:** O()
- **Space:** O()

## Edge Cases
- 
- 
- 

## Takeaways
<!-- What pattern did this problem teach? -->
"""

SOLUTION_TEMPLATE = '''"""
{number}. {title}
https://leetcode.com/problems/{slug}/

Time:  O()
Space: O()
"""
from typing import List, Optional  # noqa: F401
import pytest

class Solution:
    def solve(self):
        # Rename this method to match the LeetCode signature
        pass


if __name__ == "__main__":
    s = Solution()

    # (input, expected) pairs, include edge cases
    tests = [
        # (args, expected),
    ]

    for i, (args, expected) in enumerate(tests, 1):
        result = s.solve(*args)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {{i}}: {{status}} | got={{result}} expected={{expected}}")
        

@pytest.mark.parametrize("args, expected", tests)
def test_solution(args, expected):
    s = Solution()
    assert s.solve(*args) == expected
'''


def slugify(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def main() -> None:
    p = argparse.ArgumentParser(description="Create a new LeetCode problem folder")
    p.add_argument("number", type=int, help="LeetCode problem number")
    p.add_argument("title", help='Problem title, e.g. "Two Sum"')
    p.add_argument("topic_folder", help="Folder to group under, e.g. arrays, dp, trees")
    p.add_argument("-d", "--difficulty", default="Easy", choices=["Easy", "Medium", "Hard"])
    p.add_argument("-t", "--topics", default="", help='Tags, e.g. "Array, Hash Map"')
    args = p.parse_args()

    slug = slugify(args.title)
    file_name = f"{args.number:04d}-{slug}"
    folder = Path(args.topic_folder) / file_name

    # print(args)

    m = re.match(r"^\s*(\d{1,4})\s*[.\-:]?\s*(.+?)\s*$", args.title)
    if not m:
        raise SystemExit('Title must start with the problem number, e.g. "217 Contains Duplicate"')
    number, title = int(m.group(1)), m.group(2)

    # print(number, title)

    if folder.exists():
        raise SystemExit(f"Already exists: {folder}")
    folder.mkdir(parents=True)

    fields = dict(
        number=args.number,
        title=args.title,
        slug=slug,
        difficulty=args.difficulty,
        topics=args.topics or args.topic_folder.title(),
    )
    (folder / "README.md").write_text(README_TEMPLATE.format(**fields), encoding="utf-8")
    (folder / "solution.py").write_text(SOLUTION_TEMPLATE.format(**fields), encoding="utf-8")
    print(f"Created {folder}/")

    # Append a row to the root README progress table, if it exists
    root_readme = Path("README.md")
    if root_readme.exists():
        row = (
            f"\n| {args.number} | LC # {number} - {title} | {args.difficulty} | "
            f"{fields['topics']} | [{file_name}]({folder.as_posix()}) |\n"
        )
        with root_readme.open("a", encoding="utf-8") as f:
            f.write(row)
        print("Added row to root README.md (move it if the table isn't at the bottom)")


if __name__ == "__main__":
    main()