import time


def main(filename, part):
    input = read_input(filename)

    m = {}
    for i in input:
        if i in m:
            m[i] += 1
        else:
            m[i] = 1
        continue

    sm = sorted(m.items(), key=lambda item: item[1])

    return int(sm[-1][0]) * int(sm[-2][0]) * int(sm[-3][0]) \
        if part == 1 \
        else int(sm[0][0]) * int(sm[1][0]) * int(sm[2][0])

def read_input(filename):
    with open(filename) as file:
        return [i.rstrip() for i in file.readlines()]


assert 186276 == main("test/day1.txt", 1)
start = time.time()
print("Day 1, Part 1:", main("input/day1.txt", 1))
print("Duration: ", time.time()-start)

start = time.time()
assert 193050 == main("test/day1.txt", 2)
print("Day 1, Part 2:", main("input/day1.txt", 2))
print("Duration: ", time.time()-start)