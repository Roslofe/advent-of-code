import time, re

def part1():
  start_time = time.time()

  # Read the file and produce a mapping of location: instruction
  instructions = {}

  with open("2026/day07/data.txt", "r") as file:
    for line in file.readlines():
      # Split line by spaces, first element is the location, rest are instructions
      words = line.strip().split(" ")
      instructions[words[0]] = " ".join(words[1:])

  locations = {}

  # Process only the instructions needed for the shovel in LIFO order
  queue = [("SHOVEL", instructions["SHOVEL"])]

  while queue:
    # A location is only removed from queue if it's coordinates are found 
    location, instruction = queue[0]

    if "is at" in instruction:
      # coordinates of the location can be determined with the instruction
      x, y = re.findall("^is at ([0-9]+),([0-9]+)$", instruction)[0]
      locations[location] = (int(x), int(y))
      queue.pop(0)
    elif "from" in instruction:
      x_sign, x_dist, y_sign, y_dist, source = re.findall(
        "^is (\\+|-)([0-9]+),(\\+|-)([0-9]+) from ([A-Z]+)$", 
        instruction
      )[0]
      # If the location of the source is not known, add its instruction to the queue
      source_coords = locations.get(source)
      if not source_coords:
        queue.insert(0, (source, instructions[source]))
        continue

      # If the source is known, determine the location's coordinates and record them
      x_sign = 1 if x_sign == "+" else -1
      y_sign = 1 if y_sign == "+" else -1

      location_x = source_coords[0] + x_sign * int(x_dist)
      location_y = source_coords[1] + y_sign * int(y_dist)

      locations[location] = (location_x, location_y)
      queue.pop(0)
    else:
      # The location is in between two locations
      source_1, source_2 = re.findall("^is between ([A-Z]+) and ([A-Z]+)$", instruction)[0]

      # Check if both sources are known. If not, add them to the queue
      s1_coords = locations.get(source_1)
      s2_coords = locations.get(source_2)

      if not s1_coords or not s2_coords:
        if not s1_coords:
          queue.insert(0, (source_1, instructions[source_1]))
        if not s2_coords:
          queue.insert(0, (source_2, instructions[source_2]))
        continue

      # If both are known, determine the location and record it
      location_x = s1_coords[0] + ((s2_coords[0] - s1_coords[0]) / 2)
      location_y = s1_coords[1] + ((s2_coords[1] - s1_coords[1]) / 2)

      locations[location] = (location_x, location_y)
      queue.pop(0)

  shovel_coord = locations["SHOVEL"]
  end_time = time.time()

  print(f"Day 7 part 1:\n\tShovel coordinate: {shovel_coord}\n\tDuration: {end_time - start_time:.3f}s")



if __name__ == "__main__":
  part1()