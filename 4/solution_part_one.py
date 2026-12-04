def read_input():
    with open("input.txt", "r") as file:
        data = file.read().splitlines()
    return data

def repeating_substring(line):
    length = 1
    solved = False
    while not solved:
        substr = list(line[:length])
        found = True
        k = 0
        for i in range(len(line)):
            if line[i] == substr[k]:
                k = (k + 1) % len(substr)
                continue
            if substr[k] == '?':
                substr[k] = line[i]
                k = (k + 1) % len(substr)
                continue
            if line[i] == "?":
                k = (k + 1) % len(substr)
                continue
            if substr[k] != line[i]:
                found = False
                break

        length = length + 1
        if length > len(line):
            print("solved with no substr", line)
            return line
        if found:
            solved = True
    print("solved", substr)
    return substr

def solve(data):
    instructions = 0
    for line in data:

        instructions = instructions + len(repeating_substring(line))

    return instructions

if __name__ == '__main__':
    data = read_input()
    result = solve(data)
    print(result)
