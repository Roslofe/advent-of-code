import time

"""
  A helper function that appends i characters, starting from the i:th character to the 
  provided string in reverse order.
"""
def expand_string(prev_string, i):
  to_append = prev_string[i - 1:(i - 1) + i]
  appended = prev_string + "".join(reversed(to_append))
  return appended

def part1():
  start_time = time.time()

  with open("2026/day08/data.txt", "r") as file:
    seed = file.readline().split()[-1]
    pword_start = int(file.readline().split()[-1])
    pword_len = int(file.readline().split()[-1])

  # Determine the length the string must be to extract the password
  string_min_len = pword_start + (pword_len - 1)

  i = 1
  prev_string = seed

  # Grow the string until the password can be found
  while len(prev_string) < string_min_len:
    prev_string = expand_string(prev_string, i)
    i += 1

  # Extract password
  password = prev_string[pword_start - 1:(pword_start - 1) + pword_len]

  end_time = time.time()
  print(f"Day 8 part 1:\n\tPassword: {password}\n\tDuration: {end_time - start_time:.3f}s")


if __name__ == "__main__":
  part1()