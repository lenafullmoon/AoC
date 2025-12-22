
inputs_ = '''7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3'''


def surface_by_corners(c1, c2):
    return (abs(c1[0] - c2[0]) + 1) * (abs(c1[1] - c2[1]) + 1)


if __name__ == '__main__':
    with open('inputs/d09.txt') as fp:
        inputs_ = fp.read()
    red_tile_coords = []
    for row in inputs_.splitlines(keepends=False):
        x, y = row.split(',')
        red_tile_coords.append((int(x), int(y)))

    max_surface = 0
    for i in range(len(red_tile_coords) - 1):
        for j in range(i, len(red_tile_coords)):
            corner1 = red_tile_coords[i]
            corner2 = red_tile_coords[j]
            new_surface = surface_by_corners(corner1, corner2)
            max_surface = max(max_surface, new_surface)

    print(max_surface)
