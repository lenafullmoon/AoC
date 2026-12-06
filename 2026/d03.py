if __name__ == '__main__':
    with open('inputs/d03.txt') as fp:
        inputs_ = fp.read()
    terrain = []
    for row in inputs_.splitlines(keepends=False):
        terrain.append([c == '#' for c in row])

    tree_squares = 0
    for i in range(len(terrain)):
        for j in range(len(terrain[0])):
            if terrain[i][j]:
                for k in range(1, min(len(terrain) - i, len(terrain[0]) - j)):
                    if (
                            terrain[i][j + k]
                            and terrain[i + k][j]
                            and terrain[i + k][j + k]
                    ):
                        tree_squares += 1
    print(tree_squares)

    tree_diamonds = 0
    for i in range(len(terrain)):
        for j in range(len(terrain[0])):
            if terrain[i][j]:
                for k in range(1, min(len(terrain) - i, len(terrain[0]) - j)):
                    for r in range(0, min(j + 1, len(terrain) - k - i)):
                        if (
                                terrain[i + r][j + k]
                                and terrain[i + k + r][j + k - r]
                                and terrain[i + k][j - r]
                        ):
                            tree_diamonds += 1
    print(tree_diamonds)
