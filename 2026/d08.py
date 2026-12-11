
inputs_ = '''Seed: abcde
Password start: 60
Password length: 8'''

if __name__ == '__main__':
    with open('inputs/d08.txt') as fp:
        inputs_ = fp.read()
    seed, password_start, length = inputs_.splitlines(keepends=False)
    seed = seed.split(' ')[-1]
    password_start = int(password_start.split(' ')[-1]) - 1
    password_length = int(length.split(' ')[-1])

    pass_generator = [x for x in seed]
    n = 0
    while len(pass_generator) < password_start + password_length:
        print(n, len(pass_generator))
        pass_generator.extend(pass_generator[i] for i in range(n*2, n - 1, -1))
        n += 1

    print(''.join(
        pass_generator[password_start:password_start + password_length]
    ))
