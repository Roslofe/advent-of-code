import time

pattern_indices = {
  "r": 0,
  "o": 1,
  "y": 2,
  "g": 3,
  "b": 4,
  "v": 5
}

def part1():
  start_time = time.time()

  with open("2026/day02/data.txt", "r") as file:
    program = [char for char in file.read().strip()]

  position = 0
  distance_traveled = 0

  for waypoint in program:
    waypoint_idx = pattern_indices[waypoint]

    # Base case, the next waypoint is in the same pattern instance
    if waypoint_idx > position:
      distance_traveled += waypoint_idx - position
      
    else:
      # The next waypoint is in the next pattern instance
      remaining_pattern = len(pattern_indices) - position # Distance to next 'r'
      distance_traveled += remaining_pattern + waypoint_idx

    position = waypoint_idx

  end_time = time.time()
    
  print(f"Day 2 part 1:\n\tTotal distance: {distance_traveled}\n\tDuration: {end_time - start_time:.3f}s")


if __name__ == "__main__":
  part1()