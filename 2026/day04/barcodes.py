from itertools import batched
import time

def part1():
  start_time = time.time()

  with open("2026/day04/data.txt", "r") as file:
    lines = [line.strip() for line in file.readlines()]

  instruction_count = 0
  for line in lines:
    symbols = list(set(line))

    # If there is only one symbol, one instruction is enough
    if len(symbols) == 1:
      instruction_count += 1
      continue

    min_length = len(symbols) if "?" not in symbols else len(symbols) - 1
    # Try candidate length combinations
    instruction_length = min_length
    while True:
      # Form line into candidate pattern batches
      batches = list(batched(line, instruction_length))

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
    instruction_count += instruction_length

  end_time = time.time()

  print(f"Day 2 part 1:\n\tTotal number of instructions: {instruction_count}\n\tDuration: {end_time - start_time:.3f}s")


if __name__ == "__main__":
  part1()