with open("dec_3.txt") as f:
    lines = f.read().splitlines()

count = 0

for row, line in enumerate(lines):
    for index, char in enumerate(line):
        if char != "#":
            continue

        for right in range(index + 1, len(line)):
            if line[right] != "#":
                continue

            distance = right - index
            bottom = row + distance

            if bottom >= len(lines):
                break

            if lines[bottom][index] == "#" and lines[bottom][right] == "#":
                count += 1

print(count)