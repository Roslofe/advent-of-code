from collections import defaultdict
import time

def part1():
  start_time = time.time()

  with open("2026/day03/data.txt", "r") as file:
    lines = file.readlines()

  # Mark the coordinates of trees, and mark which squares have a tree
  has_tree = defaultdict(bool)
  tree_locations = []

  for y, line in enumerate(lines):
    tree_locations.append([])
    for x, content in enumerate(line.strip()):
      if content == "#":
        has_tree[(x, y)] = True
        tree_locations[y].append((x, y))

  squares = 0

  # Traverse each row, and check for squares
  for row in tree_locations:
    # Each processed row is treated as the top-left corner of a square
    for i, (x, y) in enumerate(row):
      for candidate_x, _ in row[i + 1:]:
        width = candidate_x - x

        # The main tree and the candidate form the top corners, check if bottom 
        # corners exist
        if has_tree[(x, y + width)] and has_tree[(candidate_x, y + width)]:
          squares += 1

  end_time = time.time()

  print(f"Day 3 part 1:\n\tTotal squares: {squares}\n\tDuration: {end_time - start_time:.3f}s")

if __name__ == "__main__":
  part1()