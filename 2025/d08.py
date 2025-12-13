def distance(point1, point2):
    a = point1[0] - point2[0]
    b = point1[1] - point2[1]
    c = point1[2] - point2[2]
    return (a ** 2 + b ** 2 + c ** 2) ** 0.5


if __name__ == '__main__':
    with open('inputs/d08.txt') as fp:
        inputs_ = fp.read()
    boxes = []
    for row in inputs_.splitlines(keepends=False):
        boxes.append(tuple(int(x) for x in row.split(',')))

    distances = []
    for i in range(len(boxes) - 1):
        for j in range(i + 1, len(boxes)):
            box1 = boxes[i]
            box2 = boxes[j]
            distances.append((i, j, distance(box1, box2)))

    distances.sort(key=lambda x: x[2])

    circuits = [{x} for x in range(len(boxes))]
    check_point = 0
    for d in distances:
        check_point += 1
        to_merge0 = None
        to_merge1 = None
        for i in range(len(circuits)):
            if d[0] in circuits[i]:
                to_merge0 = i
            if d[1] in circuits[i]:
                to_merge1 = i
        if to_merge1 != to_merge0:
            c1 = circuits.pop(max(to_merge0, to_merge1))
            c2 = circuits.pop(min(to_merge0, to_merge1))
            circuits.append(c2.union(c1))

        if check_point == 1000:
            circuits.sort(key=lambda x: len(x), reverse=True)
            print(len(circuits[0]) * len(circuits[1]) * len(circuits[2]))

        if len(circuits) == 1:
            print(boxes[d[0]][0] * boxes[d[1]][0])
            break
