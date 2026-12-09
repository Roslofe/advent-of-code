import time


def determine_trace(x, y, grid):
  potential_traces = set(["|", "-", "F", "7", "L", "J"])

  up_traces = ["|", "L", "J"]
  down_traces = ["|", "F", "7"]
  left_traces = ["-", "7", "J"]
  right_traces = ["-", "F", "L"]

  # Go over each neighbor
  # If the position is in the first row, eliminate the traces connecting up
  if y == 0:
    potential_traces.difference_update(up_traces)
  else:
    # Otherwise check the upper neighbor and eliminate candidates if needed
    upper_neighbor = grid[y - 1][x]
    if upper_neighbor in down_traces: # The current trace must connect up
      potential_traces.intersection_update(up_traces)
    elif upper_neighbor in ["-", "L", "J", "#"]: # Current trace cannot connect up
      potential_traces.difference_update(up_traces)

  # If the position is in the last row, eliminate traces going down
  if y == len(grid) - 1:
    potential_traces.difference_update(down_traces)
  else:
    # Otherwise check the bottom neighbor and eliminate candidates if needed
    lower_neighbor = grid[y + 1][x]
    if lower_neighbor in up_traces: 
      potential_traces.intersection_update(down_traces)
    elif lower_neighbor in ["-", "F", "7", "#"]:
      potential_traces.difference_update(down_traces)

  # If position is in leftmost row, eliminate candidates going left
  if x == 0:
    potential_traces.difference_update(left_traces)
  else:
    left_neighbor = grid[y][x - 1]
    if left_neighbor in right_traces:
      potential_traces.intersection_update(left_traces)
    elif left_neighbor in ["|", "7", "J", "#"]:
      potential_traces.difference_update(left_traces)

  # If position is in rightmost row, eliminate candidates connecting right
  if x == len(grid[0]) - 1:
    potential_traces.difference_update(right_traces)
  else:
    # Otherwise check right neighbor and eliminate candidates if needed
    right_neighbor = grid[y][x + 1]
    if right_neighbor in left_traces:
      potential_traces.intersection_update(right_traces)
    elif right_neighbor in ["|", "F", "L", "#"]:
      potential_traces.difference_update(right_traces)

  # If only one potential trace remains, return it
  if len(potential_traces) == 1:
    return potential_traces.pop()
  else:
    return None



def get_position_factor(x, y):
  horizontal_factor = 1 * y
  vertical_factor = 1000 * x
  return 1 + horizontal_factor + vertical_factor

def part1():
  start_time = time.time()

  with open("2026/day09/data.txt", "r") as file:
    grid = [list(line.strip()) for line in file.readlines()]

  grid_width = len(grid[0])
  grid_height = len(grid)

  trace_times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
  }

  unknown_traces = []

  printing_time = 0
  # Iterate over the entire grid once, marking down unknown traces
  for y in range(grid_height):
    for x in range(grid_width):
      trace = grid[y][x]
      if trace == ".":
        unknown_traces.append((x, y))
      elif trace != "#":
        printing_cost = trace_times[trace] * get_position_factor(x, y)
        printing_time += printing_cost


  # Iterate over the grid to determine traces until no more are found
  while True:
    discovered = []

    for x, y in unknown_traces:
      if grid[y][x] != ".":
        continue

      # Try to find the trace of the given position
      trace = determine_trace(x, y, grid)

      # If a trace is found, mark the change and calculate the printing time
      if trace:
        grid[y][x] = trace
        printing_cost = trace_times[trace] * get_position_factor(x, y)
        printing_time += printing_cost
        discovered.append((x, y))
    if len(discovered) == 0: # If no new traces have been found, stop iterating
      break

    # If not, update the set of undiscovered traces and repeat
    for coordinate in discovered:
      unknown_traces.remove(coordinate)

  end_time = time.time()

  print(f"Day 9 part 1:\n\tPrinting time: {printing_time}\n\tDuration: {end_time - start_time:.3f}s")





if __name__ == "__main__":
  part1()