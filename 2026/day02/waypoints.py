import time
from collections import Counter

pattern_indices = {
  "r": 0,
  "o": 1,
  "y": 2,
  "g": 3,
  "b": 4,
  "v": 5
}

"""
  A helper function that given the current position and the next position, returns
  the distance between them.
"""
def get_distance(position: int, next: str):
  idx = pattern_indices[next]
  
  # Base case, the next waypoint is in the same pattern instance
  if idx > position:
    distance = idx - position
    
  else:
    # The next waypoint is in the next pattern instance
    remaining_pattern = len(pattern_indices) - position # Distance to next 'r'
    distance = remaining_pattern + idx

  return distance


def part1():
  start_time = time.time()

  with open("2026/day02/data.txt", "r") as file:
    program = [char for char in file.read().strip()]

  position = 0
  distance_traveled = 0

  for waypoint in program:
    distance_traveled += get_distance(position, waypoint)

    waypoint_idx = pattern_indices[waypoint]
    position = waypoint_idx

  end_time = time.time()
    
  print(f"Day 2 part 1:\n\tTotal distance: {distance_traveled}\n\tDuration: {end_time - start_time:.3f}s")

def part2():
  start_time = time.time()

  with open("2026/day02/data.txt", "r") as file:
    program = [char for char in file.read().strip()]

  waypoint_occurrences = Counter(program)

  # Traverse the waypoints in order of furthest first
  remaining = list(waypoint_occurrences.keys())
  current = 0
  distance_traveled = 0

  while remaining:
    candidate_distances = [(candidate, get_distance(current, candidate)) for candidate in remaining]

    next_waypoint, distance = max(candidate_distances, key=lambda i: i[1])

    # If there is more than one instance of the next waypoint type, increment the distance
    if waypoint_occurrences[next_waypoint] > 1:
      distance += get_distance(pattern_indices[next_waypoint], next_waypoint) * (waypoint_occurrences[next_waypoint] - 1)

    distance_traveled += distance
    
    current = pattern_indices[next_waypoint]
    remaining.remove(next_waypoint)

  end_time = time.time()

  print(f"Day 2 part 2:\n\tTotal distance: {distance_traveled}\n\tDuration: {end_time - start_time:.3f}s")



if __name__ == "__main__":
  part1()
  part2()