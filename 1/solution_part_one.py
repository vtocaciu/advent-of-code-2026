from collections import defaultdict


def read_input():
    with open("input.txt", "r") as file:
        data = [int(line.strip()) for line in file.readlines()]
    return data

def solve(data):
    counts = defaultdict(int)
    for number in data:
        counts[number] += 1
    sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    return sorted_counts[0][0] * sorted_counts[1][0] * sorted_counts[2][0]

if __name__ == '__main__':
    data = read_input()
    result = solve(data)
    print(result)
