import re, time
from functools import partial

def part1():
  start_time = time.time()

  with open("2026/day05/data.txt", "r") as file:
    buttons = file.read().split()

  # form the functions for augmenting the numbers
  presses = []
  for button in buttons:
    match button:
      # Appending
      case n if re.search("(?<=\\[)([0-9]+)(?=\\])", n):
        to_append = re.search("(?<=\\[)([0-9]+)(?=\\])", n).group(0)
        def appending(num, param):
          return int(str(num) + param)
        presses.append(partial(appending, param=to_append))
      # Multiplication
      case n if re.search("(?<=\\[\\*)([0-9]+)(?=\\])", n):
        multiplier = re.search("(?<=\\[\\*)([0-9]+)(?=\\])", n).group(0)
        def multiplying(num, param):
          return num * int(param)
        presses.append(partial(multiplying, param=multiplier))
      # Division
      case n if re.search("(?<=\\[/)([0-9]+)(?=\\])", n):
        divisor = re.search("(?<=\\[/)([0-9]+)(?=\\])", n).group(0)
        def dividing(num, param):
          return num // int(param)
        presses.append(partial(dividing, param=divisor))
      # Replacement
      case n if re.search("(?<=\\[)([0-9]+)\\->([0-9]+)(?=\\])", n):
        before, after = re.search("(?<=\\[)([0-9]+)(?:\\->)([0-9]+)(?=\\])", n).group(1, 2)
        def replacing(num, param1, param2):
          return int(str(num).replace(param1, param2))
        presses.append(partial(replacing, param1=before, param2=after))
      # Octal
      case "[oct]":
        presses.append(lambda x: int(oct(x)[2:]))
      # Backspace
      case "[bksp]":
        presses.append(lambda x: int("0" + str(x)[:-1]))

  seen = set([0])

  # Iterate over set of potential combinations
  for i in range(len(presses)):
    current_number = 0

    # Apply first operation
    operated = presses[i](current_number)

    current_number = operated
    seen.add(current_number)

    # Repeat same process for the second operation
    for op_2 in presses:
      operated = op_2(current_number)

      if current_number == operated:
        continue

      seen.add(operated)

      # ... and the third
      for op_3 in presses:
        final = op_3(operated)
        seen.add(final)

  button_sum = sum(seen)
  end_time = time.time()

  print(f"Day 5 part 1:\n\tSum of reachable buttons: {button_sum}\n\tDuration: {end_time - start_time:.3f}s")




if __name__ == "__main__":
  part1()