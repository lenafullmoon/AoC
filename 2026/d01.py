if __name__ == '__main__':
    with open('inputs/d01.txt') as fp:
        inputs_ = fp.read()
    counts = {}
    for row in inputs_.splitlines(keepends=False):
        item_id = int(row)
        if item_id not in counts:
            counts[item_id] = 0
        counts[item_id] += 1

    sorted_counts = sorted(counts, key=counts.get, reverse=True)
    print(sorted_counts[0] * sorted_counts[1] * sorted_counts[2])
    print(sorted_counts[-1] * sorted_counts[-2] * sorted_counts[-3])
