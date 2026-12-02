import time


waypoints = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
waypoints2 = ['r', 'o', 'y', 'g', 'b', 'v']

def main(filename, part):
    input = read_input(filename)
    pattern = input if part==1 else rearrange(input)
    return travel(pattern)


def travel(pattern):
    dist = 0
    prev_pos = 0
    for i in pattern:
        pos = waypoints[i]
        rest = len(waypoints) - prev_pos
        if prev_pos < pos:
            dist += pos - prev_pos
        else:
            dist += pos + rest

        prev_pos = pos
    return dist


def rearrange(pattern):
    res = ''
    for i in 'rvbgyo':
        res += i*pattern.count(i)
    return res


def read_input(filename):
    with open(filename) as file:
        return [i.rstrip() for i in file.readlines()][0]


assert 16 == travel('obbvb')
assert 11 == travel('roygbv')
assert 30 == travel('vbgyor')
assert 35 == travel('vvvvvv')
start = time.time()
print("Day 2, Part 1:", main("input/day2.txt", 1))
print("Duration: ", time.time()-start)

assert 'rrbbyy' == rearrange('rybryb')
assert 'rvvvbg' == rearrange('vrvbvg')
start = time.time()
print("Day 2, Part 2:", main("input/day2.txt", 2))
print("Duration: ", time.time()-start)