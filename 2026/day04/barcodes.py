from itertools import batched
import time

"""
  A helper function that, given a barcode, returns the minimum number of instructions needed
  to construct it. 
"""
def find_min_instructions(barcode):
  symbols = list(set(barcode))

  if len(symbols) == 1:
    return 1

  min_length = len(symbols) if "?" not in symbols else len(symbols) - 1
  # Try candidate length combinations
  instruction_length = min_length
  while True:
    # Form line into candidate pattern batches
    batches = list(batched(barcode, instruction_length))

    valid_pattern = True

    # Iterate over the batches, and check the characters. If we encounter a case where a position
    # has different characters (excluding '?', the length cannot produce the pattern)
    for i in range(max(len(pattern) for pattern in batches)):
      characters = list(set(pattern[i] for pattern in batches if len(pattern) >= i + 1 and pattern[i] != "?"))

      if len(characters) > 1:
        valid_pattern = False
        break

    if valid_pattern:
      break
    else:
      instruction_length += 1
  return instruction_length

def part1():
  start_time = time.time()

  with open("2026/day04/data.txt", "r") as file:
    lines = [line.strip() for line in file.readlines()]

  instruction_count = 0
  for line in lines:    
    instruction_count += find_min_instructions(line)

  end_time = time.time()

  print(f"Day 4 part 1:\n\tTotal number of instructions: {instruction_count}\n\tDuration: {end_time - start_time:.3f}s")

def part2():
  start_time = time.time()
  
  with open("2026/day04/data.txt", "r") as file:
    barcode = file.read().replace("\n", "") # Read one big barcode

  instruction_count = find_min_instructions(barcode)

  end_time = time.time()

  print(f"Day 4 part 2:\n\tTotal number of instructions: {instruction_count}\n\tDuration: {end_time - start_time:.3f}s")


if __name__ == "__main__":
  part1()
  part2()