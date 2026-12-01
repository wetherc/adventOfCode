import os
import math
from collections import Counter
from typing import List, Tuple


def load_input(test: bool=False) -> List[int]:
    filename = 'input' if not test else 'sample'
    with open(
        os.path.dirname(os.path.abspath(__file__)) + f'/{filename}.txt',
        'r'
    ) as f:
        input = [int(elem) for elem in f.read().splitlines()]
    return input


if __name__ == '__main__':
    input = load_input(test=False)
    occurrences = Counter(input)

    print(math.prod([elem[0] for elem in occurrences.most_common(3)]))
    print(math.prod([elem[0] for elem in occurrences.most_common()[-3:]]))
