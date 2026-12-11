import time

def part1():
  start_time = time.time()

  with open("2026/day11/data.txt", "r") as file:
    operations = [line.strip() for line in file.readlines()]


  # Set the initial accumulator value
  acc = 2026
  # Process each instruction, and increment the accumulator accordingly
  for operation in operations:
    operation_parts = operation.split(" ")

    # If there is a condition, check if it is fulfilled
    if len(operation_parts) > 5:
      comparison_value = int(operation_parts[-1])
      greater = operation_parts[7] == ">"

      condition_matches = acc > comparison_value if greater else acc < comparison_value

      # If the condition isn't fulfilled, continue to the next operation
      if not condition_matches:
        continue

    # Extract the parts of the operation
    op_1 = acc if operation_parts[2] == "acc" else int(operation_parts[2])
    addition = operation_parts[3] == "+"
    op_2 = acc if operation_parts[4] == "acc" else int(operation_parts[4])

    # Update acc
    acc = op_1 + op_2 if addition else op_1 - op_2

  end_time = time.time()
  print(f"Day 11 part 1:\n\tLocation ID: {acc}\n\tDuration: {end_time - start_time:.3f}s")


if __name__ == "__main__":
  part1()