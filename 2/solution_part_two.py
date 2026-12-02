from collections import defaultdict

ORDER = 'roygbv'
PAIRS = {letter: key for key, letter in enumerate(ORDER)}

def read_input():
    with open("input.txt", "r") as file:
        data = file.read().strip()
    return data

def get_next_best_letter(current_letter, occurences):
    if current_letter in occurences:
        return current_letter, len(ORDER)
    steps = 0
    for i in range(PAIRS[current_letter]-1, -1, -1):
        steps = steps + 1
        if ORDER[i] in occurences:
            return ORDER[i], len(ORDER)-steps
    for i in range(len(ORDER)-1, PAIRS[current_letter], -1):
        if ORDER[i] in occurences:
            return ORDER[i], i
    raise ValueError('u fucked up')

def solve(data):
    occurences = defaultdict(int)
    for letter in data:
        occurences[letter] += 1
    distance = 0
    letter = 'r'
    while occurences:
        next_letter, new_distance = get_next_best_letter(letter, occurences)
        letter = next_letter
        distance = distance + new_distance + 6 * (occurences[letter] - 1)
        del occurences[letter]
    return distance


if __name__ == '__main__':
    data = read_input()
    result = solve(data)
    print(result)
