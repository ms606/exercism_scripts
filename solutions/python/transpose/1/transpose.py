def transpose(text):
    lines = text.splitlines()
    if not lines:
        return ""

    max_len = max(len(line) for line in lines)
    result = []

    for col in range(max_len):
        # Grab the character at index `col`, or None if the line is too short
        row = [line[col] if col < len(line) else None for line in lines]

        # Remove trailing None padding
        while row and row[-1] is None:
            row.pop()

        # Replace any remaining internal None values with spaces
        result.append("".join(" " if ch is None else ch for ch in row))

    return "\n".join(result)


print(transpose('abc cde \n sdfasf \n asdfadsfda \n fdsads\n '))
