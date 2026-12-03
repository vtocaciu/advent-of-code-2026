def read_input():
    with open("input.txt", "r") as file:
        data = [[1 if ch == "#" else 0 for ch in line] for line in file.read().splitlines()]
    return data

def solve(data):
    squares = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == 1:
                for num_x in range(1, len(data[0])):
                    for num_y in range(len(data)):
                        if (j - num_y >= 0 and
                                j + num_x < len(data[0]) and
                                i + num_x + num_y < len(data) and
                                data[i + num_y][j + num_x] == 1 and
                                data[i + num_y + num_x][j + num_x - num_y] == 1 and
                                data[i + num_x][j - num_y] == 1):
                            squares = squares + 1
    return squares

if __name__ == '__main__':
    data = read_input()
    result = solve(data)
    print(result)
