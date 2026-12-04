import time

def main(filename, part):
    input = read_input(filename)
    return squares(input) if part==1 else rot_squares(input)


def squares(input: list[str]):
    s = 0
    size = len(input)
    for y in range(0, size-1):
        for x in range(0, size-1):
            if input[y][x] == '#':
                for i in range(1, size):
                    if y+i >= size: continue
                    if x+i >= size: continue
                    if input[y+i][x] == '#' and input[y][x+i] == '#' and input[y+i][x+i] == '#':
                        s += 1
    return s


def rot_squares(input: list[str]):
    s = 0
    size = len(input)
    for y in range(0, size):
        for x in range(0, size):
            if input[y][x] == '#':
                for j in range(0, size+1):
                    for i in range(1, size+1):
                        if y+i >= size or x+j >= size: continue
                        ney,nex = y+i,x+j
                        dy,dx = ney-y, nex-x
                        if input[ney][nex] == '#':
                            sey,sex = ney+dx,nex-dy
                            swy,swx = sey-dy,sex-dx
                            if in_range((sey,sex), size) and input[sey][sex] == '#' and in_range((swy,swx), size) and input[swy][swx] == '#':
                                s += 1
    return s


def in_range(point, size):
    x,y=point
    return 0 <= x < size and 0 <= y < size


def read_input(filename):
    with open(filename) as file:
        return [i.rstrip() for i in file.readlines()];


# print(read_input("test/day3.txt"))
# # squares(['#...#', '.....', '.....', '.....', '#...#'])
assert 1 == squares(['#...#', '.....', '.....', '.....', '#...#'])
assert 1 == squares(['.#..#', '.....', '.....', '.#..#', '.....'])
assert 1 == squares(['.....', '.....', '.##..', '.##..', '.....'])
assert 1 == squares(['#.###', '.##.#', '##.##', '.#.#.', '.##.#'])
assert 2 == squares(['#..#', '.##.', '.##.', '#..#'])
assert 2 == squares(['#...#', '.....', '..#.#', '.....', '#.#.#'])
assert 2 == squares(['#...#..', '.......', '..#...#', '.......', '#...#..', '.......', '..#...#'])
assert 2 == squares(['.##..', '.##.#', '.....', '#.##.', '..##.'])
assert 5 == squares(['#.#.#', '.....', '#.#.#', '.....', '#.#.#'])
assert 30 == squares(['#####', '#####', '#####', '#####', '#####'])

start = time.time()
print("Day 3, Part 1:", main("input/day3.txt", 1))
print("Duration: ", time.time()-start)

assert 1 == rot_squares(['#...#', '.....', '.....', '.....', '#...#'])
assert 1 == rot_squares(['.#...', '....#', '.....', '#....', '...#.'])
assert 1 == rot_squares(['..#..', '.....', '#...#', '.....', '..#..'])
assert 1 == rot_squares(['....#..', '.......', '#......', '.......', '......#', '.......', '..#....'])
assert 6 == rot_squares(['#..#..#', '.......', '.......', '#..#..#', '.......', '.......', '#..#..#'])
assert 6 == rot_squares(['..#....', '....#..', '.#....#', '...#...', '#....#.', '..#....', '....#..'])
assert 5 == rot_squares(['#.###', '.##.#', '##.##', '.#.#.', '.##.#'])
assert 196 == rot_squares(['#######', '#######', '#######', '#######', '#######', '#######', '#######'])

start = time.time()
print("Day 3, Part 2:", main("input/day3.txt", 2))
print("Duration: ", time.time()-start)