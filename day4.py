import numpy as np
import math


def check_equality(pattern, str2, step):
    chars = list(pattern)
    j = 0
    for i in range(len(str2)):
        if not (chars[j] == str2[i] or chars[j] == "?" or str2[i] == "?"):
            return False
        if chars[j] == "?" and not str2[i] == "?":
            chars[j] = str2[i]
        j = j + 1 if j + 1 < step else 0

    return True


def get_shortest_pattern(string):
    shortest_pattern = None
    string_length = len(string)
    shortest_pattern_length = string_length
    pl1 = math.floor(string_length / 2)

    # First Half
    r = pl1
    while r > 0:
        testing_string = string
        testing_string_length = len(testing_string)
        testing_pattern = testing_string[:r]
        testing_pattern_length = len(testing_pattern)

        str1 = testing_pattern
        str2 = testing_string
        if (
            check_equality(str1, str2, testing_pattern_length)
            and testing_pattern_length < shortest_pattern_length
        ):
            shortest_pattern = testing_pattern
            shortest_pattern_length = testing_pattern_length
        r -= 1

    if not shortest_pattern:
        # Second Half
        shortest_pattern = string
        r = string_length - 1
        while r > pl1:
            testing_pattern = string[:r]
            testing_pattern_length = len(testing_pattern)
            str1 = string[: string_length - r]
            str2 = string[r:string_length]
            if (
                check_equality(str1, str2, testing_pattern_length)
                and testing_pattern_length < shortest_pattern_length
            ):
                shortest_pattern = testing_pattern
                shortest_pattern_length = testing_pattern_length
            r -= 1

    return shortest_pattern_length


def sol(lines):
    res = 0
    for line in lines:
        curr = get_shortest_pattern(line)
        res += curr
    return res


def day4():
    with open("./inputs/day4/1.txt", "r") as f:
        lines = [line.strip() for line in f]
        print(f"Part 1 -> {sol(lines)}")
        print(f"Part 2 -> {sol([''.join(lines)])}")


day4()
