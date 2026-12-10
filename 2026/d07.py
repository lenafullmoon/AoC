
inputs_ = '''A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B'''


def resolve_loc(point: str, loci_map: dict):
    loc = loci_map[point]
    if loc.startswith('at '):
        x, y = loc[3:].split(',')
        return int(x), int(y)

    if loc.startswith('between '):
        a, b = loc[8:].split(' and ')
        ax, ay = resolve_loc(a, loci_map)
        bx, by = resolve_loc(b, loci_map)
        return (ax + bx) // 2, (ay + by) // 2

    coord, frm = loc.split(' from ')
    coordx, coordy = coord.split(',')
    lx, ly = resolve_loc(frm, loci_map)
    return lx + int(coordx), ly + int(coordy)


if __name__ == '__main__':
    with open('inputs/d07.txt') as fp:
        inputs_ = fp.read()
    loci = {}
    for row in inputs_.splitlines(keepends=False):
        loc, where = row.split(' is ')
        loci[loc] = where

    print(resolve_loc('SHOVEL', loci))
