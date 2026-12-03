def read_input():
    with open("input.txt", "r") as file:
        data = [[1 if ch == "#" else 0 for ch in line] for line in file.read().splitlines()]
    return data

def solve(data):
    squares = 0
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j] == 1:
                for num in range(1,len(data)):
                    if (i+num < len(data) and j+num < len(data[i]) and
                            data[i+num][j] == 1 and data[i][j+num] == 1 and data[i+num][j+num] == 1):
                        squares = squares + 1
    return squares
if __name__ == '__main__':
    data = read_input()
    result = solve(data)
    print(result)
