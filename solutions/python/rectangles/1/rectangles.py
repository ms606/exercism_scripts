def rectangles(strings):
    if not strings:
        return 0

    rows = len(strings)
    cols = max(len(row) for row in strings)
    # Pad rows with spaces so all rows have the same length
    grid = [row.ljust(cols) for row in strings]

    # Find coordinates of all '+' corners
    corners = [
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == "+"
    ]

    count = 0
    # Check every pair of corners as top-left (r1, c1) and bottom-right (r2, c2)
    for i, (r1, c1) in enumerate(corners):
        for r2, c2 in corners[i + 1 :]:
            if r1 < r2 and c1 < c2:
                # Top-right and bottom-left must also be '+'
                if grid[r1][c2] == "+" and grid[r2][c1] == "+":
                    # Verify horizontal edges contain only '-' or '+'
                    top_valid = all(grid[r1][c] in "-+" for c in range(c1 + 1, c2))
                    bottom_valid = all(grid[r2][c] in "-+" for c in range(c1 + 1, c2))
                    # Verify vertical edges contain only '|' or '+'
                    left_valid = all(grid[r][c1] in "|+" for r in range(r1 + 1, r2))
                    right_valid = all(grid[r][c2] in "|+" for r in range(r1 + 1, r2))

                    if top_valid and bottom_valid and left_valid and right_valid:
                        count += 1

    return count
