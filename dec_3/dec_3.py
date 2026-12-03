with open("dec_3.txt") as f:
    lines = f.read().splitlines()

height = len(lines)
width = len(lines[0])
count = 0

for y, line in enumerate(lines):
    for x, char in enumerate(line):
        if char != "#":
            continue

        for dy in range(height - y):
            for dx in range(1, width - x):

                bx, by = x + dx, y + dy
                cx, cy = bx - dy, by + dx
                dx2, dy2 = x - dy, y + dx

                if dx2 < 0 or cy >= height:
                    continue

                if (
                    lines[by][bx] == "#"
                    and lines[cy][cx] == "#"
                    and lines[dy2][dx2] == "#"
                ):
                    count += 1

print(count)