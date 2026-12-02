import itertools
import numpy as np
from collections import Counter

inp = "brgvvbbrbvgbgbrggoogrrrgvborrbrrrogrvbgobrrrgrbgrbvgrvrrgbbbrgrvgbrgbbgoogbrgggrvrrrrrrvrbbogbbbvroovgrggvobrgbrorbogorbbbovoorogrrbgvrgrrroobrvrorrgggvbovbrbgrgbroovrogogrbgbvgoggvobgrvbvgoogroorgbrrvvrbgrgvovbgggvooorgrrvbbrbgbgbbrogogbovrrbborvrgogrogovrrbvrgrbggrrggggrbgbrvogbggrvgvrrbobrovgvbrvgbrobrrrrrbgrrbvrogrboogrorrbvbgrggrrbrrbborrrbgvgrbrgogvorrgbbgbgobvgrgbbggrrbrrbggrvgggvrovrroggrorrrvgrvovvvrrbbbrbrvbbvrrorgborbbgrggrbvvgvbbbgrbgoovvbgbvgogovrvrgggbggrorgggrrbboboobogrbbrrvgrbgbbvrbrogogbgrbbgvgorogbvgrgobvrvgooovrgovgrvgrgvbbbvggggrrrggoobvvvvrorvbgogrrbgbbrgvgrvbvggogbogvrrgrvobborvbrorborbrvgrrrroggggvggvgggbgbvbbrooggvgbbovrovrbrrroogobvobrvrggvgogororbggoobggbbooboovrvogorvvbggrbgrbrbgoggbbvrogoorogrgbbggorgbggggogbovrrgrbrobrgroobbggbgbrrgrrrbgbrgbbrvggrbvgroogrrrrrbbrgvgvgorovvvobbgoobovvrvgobroggbgbgbbbvrggbgorogogvrgggoboogvvvrrbbogorgrgrrorrrgrrrrvrgbrbbgrrgvggvogogbvororrrobggrrogovbbrobogbbovrrgrgvgrrrorvgbrbbgbgrvorrrbvoovrggbvbgrgvrorvobvgrrgvgrrovbrbgvbbobgrggogbborrrrbrrbbgogovrrrogoggrovrrgrrvgvggvgrobbobvoovrggo"

program = np.array(list(inp))
steps = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


# Part 1
def calculate_distance(input_program):
    base = 0
    curr = 0
    for pos in input_program:
        if base + steps[pos] <= curr:
            base += 6
        curr = base + steps[pos]
    return curr


print(f"Part 1 -> {calculate_distance(program)}")


# Part 2
characters_in_program = np.unique(program)
counts = dict(+Counter(inp))
ranks = [steps[char] for char in characters_in_program]
characters_in_program_sorted_ascending = characters_in_program[np.argsort(ranks)]
print(characters_in_program_sorted_ascending)
num_chars_minus_one = len(characters_in_program_sorted_ascending)
charFirst = characters_in_program_sorted_ascending[0]
final = charFirst * counts[charFirst]
for right in range(num_chars_minus_one - 1, 0, -1):
    charRight = characters_in_program_sorted_ascending[right]
    final += charRight * counts[charRight]
final_program = np.array(list(final))
print(final_program)
print(f"Part 2 -> {calculate_distance(final_program)}")
