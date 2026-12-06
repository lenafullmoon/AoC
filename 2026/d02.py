if __name__ == '__main__':
    with open('inputs/d02.txt') as fp:
        inputs_ = fp.read()
    waypoints = "roygbv"
    distance = 0
    counts = {
        'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0
    }
    for wp in inputs_:
        new_point = waypoints.index(wp)
        old_point = distance % len(waypoints)
        if new_point == old_point:
            distance += len(waypoints)
        elif old_point < new_point:
            distance += new_point - old_point
        else:
            distance += len(waypoints) + new_point - old_point
        counts[wp] += 1
    print(distance)

    longest_distance = len(waypoints) * counts[waypoints[0]]
    last_point = 'r'
    for i in range(len(waypoints) - 1, 0, -1):
        if counts[waypoints[i]] == 0:
            continue
        longest_distance += (i - waypoints.index(last_point)) % len(waypoints)
        longest_distance += len(waypoints) * (counts[waypoints[i]] - 1)
        last_point = waypoints[i]
    print(longest_distance)
