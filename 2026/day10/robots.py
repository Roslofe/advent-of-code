import time
from collections import defaultdict
import math

"""
  Given a coordinate, returns the coordinates of neighboring regions which a robot could enter.
"""
def neighbors(coordinates, grid):
  x, y = coordinates
  # No diagonal movement allowed
  candidates = [(x, y - 1), (x, y + 1), (x - 1, y), (x + 1, y)]

  # Filter out any crystal regions before returning the neighbor coordinates
  candidates = [c for c in candidates if grid[c[1]][c[0]] != "#"]
  return candidates

"""
  A helper function that discovers the length of the shortest path from the start to any of the targets.
  Utilizes depth-first search.
"""
def dfs(start, targets, grid):
  distances = defaultdict(lambda: math.inf) # If undiscovered, the distance is infinite

  # set the distance to the start node to be 0, and initialize a FIFO queue
  distances[start] = 0
  seen = set([start])
  queue = [start]

  while queue:
    # Take an item from the queue, and find its neighbors
    current = queue.pop(0)
    current_dist = distances[current]
    neighbor_regions = neighbors(current, grid)

    for neighbor in neighbor_regions:
      # For each neighboring region, update the distance if appropriate, and add to queue if not seen before
      distances[neighbor] = min(distances[neighbor], current_dist + 1)
      if neighbor not in seen:
        seen.add(neighbor)
        queue.append(neighbor)

  # Once the entire grid has been processed, return the smallest distance to a target
  return min(distances[target] for target in targets)




def part1():
  start_time = time.time()

  grids = [] # Store each grid separately
  with open("2026/day10/data.txt", "r") as file:
    grid = []
    line = file.readline()
    while line:
      # If an empty line is discovered, start a new grid
      if line == "\n": 
        grids.append(grid)
        grid = []
      else:
        grid.append(line.strip())

      line = file.readline()

    if grid:
      grids.append(grid)

  instruction_product = 1

  # Process each grid separately
  for grid in grids:
    # Record the locations of the robots and shelters
    robots = []
    shelters = []

    for y in range(1, len(grid) - 1): # First and last row are only crystals
      for x in range(1, len(grid[0]) -1): # First and last column are only crystals
        region = grid[y][x]
        if region == "@":
          robots.append((x, y))
        elif region == "S":
          shelters.append((x, y))

    # For each robot, determine the minimum instructions to reach a shelter
    instructions_needed = [dfs(robot, shelters, grid) for robot in robots]

    # Add the instruction count to the final product
    instruction_product *= sum(instructions_needed)

  end_time = time.time()

  print(f"Day 10 part 1:\n\tMultiplied instructions: {instruction_product}\n\tDuration: {end_time - start_time:.3f}s")


if __name__ == "__main__":
  part1()