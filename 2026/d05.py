
inputs_ = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''


class Button:
    def __init__(self, description: str):
        self.command = description.lstrip('[').rstrip(']')

    def __call__(self, display):
        if self.command == 'bksp':
            return '0' if len(display) == 1 else display[:-1]
        elif self.command == 'oct':
            return format(int(display), 'o')
        elif self.command.startswith('/'):
            x = int(self.command[1:])
            return '0' if display == '0' else str(int(display) // x)
        elif self.command.startswith('*'):
            x = int(self.command[1:])
            return '0' if display == '0' else str(int(display) * x)
        elif '->' in self.command:
            x1, x2 = self.command.split('->')
            return ''.join(x2 if c == x1 else c for c in display)
        else:
            return self.command if display == '0' else display + self.command


def press_button(displays, created_numbers, buttons):
    if not displays:
        return
    new_displays = []
    for display in displays:
        for b in buttons:
            if b.command in created_numbers[display]:
                continue
            created_numbers[display].append(b.command)
            new_display = b(display)

            if len(new_display) > 4:
                continue
            if new_display not in created_numbers:
                created_numbers[new_display] = []
            new_displays.append(new_display)
    press_button(new_displays, created_numbers, buttons)


if __name__ == '__main__':
    with open('inputs/d05.txt') as fp:
        inputs_ = fp.read()

    buttons = [Button(x) for x in inputs_.split(' ')]

    created_numbers = {'0'}
    for b in buttons:
        dis = '0'
        dis1 = b(dis)
        created_numbers.add(dis1)
        for b1 in buttons:
            dis2 = b1(dis1)
            created_numbers.add(dis2)
            for b2 in buttons:
                dis3 = b2(dis2)
                created_numbers.add(dis3)
    print(sum(int(x) for x in created_numbers))

    created_numbers_from_there_button = {'0': []}

    press_button(['0'], created_numbers_from_there_button, buttons)
    print(sum(int(x) for x in created_numbers_from_there_button.keys()))


