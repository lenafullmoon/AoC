def find_repeating_instruction(line):
    for instruction_len in range(1, len(line) + 1):
        repeating = line[:instruction_len]
        if matching(repeating, line[instruction_len:]):
            return instruction_len


def matching(candidate: str, segment: str):
    fixed_candidate = [c for c in candidate]
    c_len = len(candidate)
    for i in range(len(segment)):
        if segment[i] == '?' or segment[i] == fixed_candidate[i%c_len]:
            continue
        elif fixed_candidate[i % c_len] == '?':
            fixed_candidate[i % c_len] = segment[i]
        else:
            return False
    return True


if __name__ == '__main__':
    with open('inputs/d04.txt') as fp:
        inputs_ = fp.read()
    total_instructions = 0
    for row in inputs_.splitlines(keepends=False):
        total_instructions += find_repeating_instruction(row)
    print(total_instructions)

    big_instruction = find_repeating_instruction(''.join(inputs_.splitlines()))
    print(big_instruction)

