import time
from collections import Counter

"""
  A helper function for reading the data and returning the occurrence count of each ID
"""
def parse_ids():
  with open("./2026/day01/data.txt", "r") as file:
    id_list = [int(line.strip()) for line in file.readlines()]

  # Determine the occurrences of each ID
  id_counts = Counter(id_list)

  return id_counts

def part1():
  start_time = time.time()

  id_counts = parse_ids()

  # Determine the top 3 and multiply them together
  top_3 = id_counts.most_common(3)
  combination = top_3[0][0] * top_3[1][0] * top_3[2][0]

  end_time = time.time()

  print(f"Day 1 part 1:\n\tMultiplied IDs: {combination}\n\tDuration: {end_time - start_time:.3f}s")

def part2():
  start_time = time.time()

  id_counts = parse_ids()

  # Determine the least common IDs and multiply them together
  bottom_3 = id_counts.most_common()[-3:]
  combination = bottom_3[0][0] * bottom_3[1][0] * bottom_3[2][0]

  end_time = time.time()
  
  print(f"Day 1 part 1:\n\tMultiplied IDs: {combination}\n\tDuration: {end_time - start_time:.3f}s")

if __name__ == "__main__":
  part1()
  part2()