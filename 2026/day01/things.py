import time
from collections import Counter

def part1():
  start_time = time.time()

  with open("./2026/day01/data.txt", "r") as file:
    id_list = [int(line.strip()) for line in file.readlines()]

  # Determine the occurrences of each ID, and multiply the top 3 together
  id_counts = Counter(id_list)
  top_3 = id_counts.most_common(3)
  combination = top_3[0][0] * top_3[1][0] * top_3[2][0]

  end_time = time.time()

  print(f"Day 1 part 1:\n\tMultiplied IDs: {combination}\n\tDuration: {end_time - start_time:.3f}s")


if __name__ == "__main__":
  part1()