def read_input():
    with open("input.txt", "r") as file:
        data = file.read().strip()
    return data

def solve(data):
    order = 'roygbv'
    directions = {letter: key for key, letter in enumerate(order)}
    distance = 0
    current_pos = 0
    for direction in data:
        next = directions[direction]
        if next == current_pos:
            distance = distance + len(order)
        elif next > current_pos:
            distance = distance + (next - current_pos)
        else:
            distance = distance + len(order) - current_pos + next
        current_pos = next
    return distance



if __name__ == '__main__':
    data = read_input()
    result = solve(data)
    print(result)
