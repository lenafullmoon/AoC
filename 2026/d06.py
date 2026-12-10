if __name__ == '__main__':
    with open('inputs/d06.txt') as fp:
        inputs_ = fp.read()
    grid = {}
    for row in inputs_.splitlines(keepends=False):
        light_from, lights_to = row.split('-')
        light_from = int(light_from)
        for light_to in [int(lt) for lt in lights_to.split(',')]:
            if light_from not in grid:
                grid[light_from] = set()
            if light_to not in grid:
                grid[light_to] = set()
            grid[light_from].add(grid)
            grid[light_to].add(light_from)

    corner_light_id = -1
    for light_id, connections in grid.items():
        if len(connections) == 2:
            corner_light_id = light_id
            break

    closed_off = {corner_light_id}
    diagonal = 0
    center = corner_light_id
    while (diagonal * 2 + 1) ** 2 < len(grid):
        diagonal += 1
        corner_connections = grid[center] - closed_off
        closed_off = closed_off.union(grid[center])
        path1 = corner_connections.pop()
        path2 = corner_connections.pop()
        center = (grid[path1].intersection(grid[path2]) - closed_off).pop()
        closed_off = closed_off.union(grid[path1]).union(grid[path2])
    print(center)

