import os
import math
from collections import Counter


def load_input(test: bool=False) -> List[str]:
    filename = "input" if not test else "sample"
    with open(
        os.path.dirname(os.path.abspath(__file__)) + f"/{filename}.txt",
        "r"
    ) as f:
        input = [*f.read().strip("\n")]
    return input


def get_distance(seq: list[str], start: str, end: str) -> int:
    start_idx = seq.index(start)
    try:
        end_idx = seq.index(end)
    except ValueError as e:
        print(seq)
        print(start)
        print(end)

    # len(seq) == 6
    # [0, 3] -> distance 3
    #   6 - (0 - 3) = 9 | 9 % 6 == 3
    # [3, 1] -> distance 4
    #   6 - (3 - 1) = 4 | 4 % 6 == 4
    # [2, 2] -> distance 6
    #   (2 - 2) - 6 = -6 | -6 % 6 == 0
    seq_len = len(seq)
    distance = (seq_len - (start_idx - end_idx)) % seq_len
    return distance if distance != 0 else seq_len


def get_furthest_instruction(seq: list[str], start: str, available_instructions: list[str]) -> tuple[str, int]:
    farthest_instruction = ("", -1)
    for instruction in available_instructions:
        distance = get_distance(seq, start, instruction)
        if distance > farthest_instruction[1]:
            farthest_instruction = (instruction, distance)
    return farthest_instruction


if __name__ == "__main__":
    input = load_input(test=False)
    sequence = list("roygbv")

    pos: str = sequence[0]
    travel_distance = 0
    for instruction in input:
        travel_distance += get_distance(sequence, pos, instruction)
        pos = instruction
    print(travel_distance)

    pos = sequence[0]
    travel_distance = 0
    available_inputs: dict[str, int] = dict(Counter(input))
    for step in range(len(input)):
        next_instruction, next_distance = get_furthest_instruction(sequence, pos, available_inputs.keys())
        pos = next_instruction
        travel_distance += next_distance
        available_inputs[next_instruction] -= 1

        if available_inputs[next_instruction] == 0:
            available_inputs.pop(next_instruction)

    print(travel_distance)
