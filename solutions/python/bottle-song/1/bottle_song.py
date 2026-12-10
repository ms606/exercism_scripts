NUMBERS = [
    "no", "one", "two", "three", "four",
    "five", "six", "seven", "eight", "nine", "ten"
]


def _bottle_word(count: int) -> str:
    return "bottle" if count == 1 else "bottles"


def _verse(count: int) -> list[str]:
    current = NUMBERS[count].capitalize()
    remaining = NUMBERS[count - 1]
    word_now = _bottle_word(count)
    word_next = _bottle_word(count - 1)

    line_1_2 = f"{current} green {word_now} hanging on the wall,"
    line_3 = f"And if {NUMBERS[1]} green bottle should accidentally fall,"
    line_4 = f"There'll be {remaining} green {word_next} hanging on the wall."

    return [line_1_2, line_1_2, line_3, line_4]


def recite(start: int, take: int = 1) -> list[str]:
    lines: list[str] = []
    for i in range(take):
        current_count = start - i
        if lines:
            lines.append("")
        lines.extend(_verse(current_count))
    return lines
