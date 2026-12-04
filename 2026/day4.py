import time

def main(filename, part):
    input = read_input(filename)
    if part == 2:
        input = [''.join(input)]
    return barcode(input)


def barcode(input: list[str]):
    s = 0
    for str in input:
        for length in range(1, len(str) + 1):
            found = True
            pattern = {}
            for i in range(len(str) - 1, -1, -1):
                pos = i % length
                c = str[i]
                if c == '?': continue
                if pos in pattern and pattern[pos] != c:
                    found = False
                    break
                else:
                    pattern[pos] = c

            if found:
                # print('found!', length)
                s += length
                break

    return s


def read_input(filename):
    with open(filename) as file:
        return [i.rstrip() for i in file.readlines()]


assert 3 == barcode(['rgbrgbrgbr'])
assert 2 == barcode(['?rv'])
assert 5 == barcode(['o??v???y'])
assert 4 == barcode(['??bg?v??'])
assert 1 == barcode(['??b?????'])
assert 1 == barcode(['???'])
assert 16 == main("test/day4.txt", 1)

start = time.time()
print("day 4, Part 1:", main("input/day4.txt", 1))
print("Duration: ", time.time()-start)

assert 16 == barcode(['rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r'])
start = time.time()
print("day 4, Part 2:", main("input/day4.txt", 2))
print("Duration: ", time.time()-start)