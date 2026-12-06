import time
from collections import defaultdict

# Determine the next coordinate based on a known coordinate and a direction
# Assumes that the largest coordinate is at the bottom right
def determine_coordinate(known, direction):
  x, y = known
  match direction:
    case 0: # right
      return (x + 1, y)
    case 1: # down
      return (x, y + 1)
    case 2: # left
      return (x - 1, y)
    case 3: # up
      return (x, y - 1)


def part1():
  start_time = time.time()

  with open("2026/day06/data.txt", "r") as file:
    lines = file.readlines()

  # Construct the information about which lights each light is connected to
  connections = defaultdict(list)

  for line in lines:
    main_light, connected_to = line.strip().split("-") 
    connected_to = connected_to.split(",")

    # Add connections, accounting for bidirectionality
    for other_light in connected_to:
      connections[main_light].append(other_light)
      connections[other_light].append(main_light)

  connections = list(connections.items())

  # Get the corner and edge lights
  edges = [(light, neighbours) for (light, neighbours) in connections if len(neighbours) < 4]

  # get one edge to select as top left (coordinate (0, 0))
  top_left = sorted(edges, key=lambda x: len(x[1]))[0]
  edges.remove(top_left)
  connections.remove(top_left)

  light_to_coord = {
    top_left[0]: (0, 0)
  }
  coord_to_light = {
    (0, 0): top_left[0]
  }

  processing = top_left[0]
  direction = 0 # Traverse directions in clockwise order (0 = right, 1 = down etc.)

  # Keep track of highest coordinates
  max_x = 0
  max_y = 0

  # Go through the edges to produce the borders of the light grid
  while edges:
    # Select next unprocessed neigbour of the current light
    light_id, related = [edge for edge in edges if processing in edge[1]][0]
    edges.remove((light_id, related))
    connections.remove((light_id, related))

    next_coordinate = determine_coordinate(light_to_coord[processing], direction)
    light_to_coord[light_id] = next_coordinate
    coord_to_light[next_coordinate] = light_id

    # If we've encountered a corner, change direction
    if len(related) == 2:
      direction += 1
    processing = light_id
    
    max_x = max(max_x, next_coordinate[0])
    max_y = max(max_y, next_coordinate[1])

  middle_coordinate = (int(max_x / 2), int(max_y / 2))
  
  # Start expanding the grid row by row, until the middle coordinate is found
  # The top and bottom rows, as well as the first and last of each row are already found
  target_x = 1
  target_y = 1
  while connections:
    # get the lights above and to the left of the target
    top = coord_to_light[(target_x, target_y - 1)]
    left = coord_to_light[(target_x - 1, target_y)]

    target_light, related = [connection for connection in connections if top in connection[1] and left in connection[1]][0]
    connections.remove((target_light, related))
    light_to_coord[target_light] = (target_x, target_y)
    coord_to_light[(target_x, target_y)] = target_light

    # If the midpoint is found, stop building the drid
    if (target_x, target_y) == middle_coordinate:
      break
    elif target_x == middle_coordinate[0]:
      # Only the top-left quadrant needs to be built, so change the row
      target_x = 1
      target_y += 1
    else:
      target_x += 1

  end_time = time.time()

  print(f"Day 6 part 1:\n\tMiddle light: {coord_to_light[middle_coordinate]}\n\tDuration: {end_time - start_time:.3f}s")






if __name__ == "__main__":
  part1()