import aoc.utils.core as utils

START_POSITION = 50


def solve(count_during: bool = False) -> int:
    pos = START_POSITION
    zero_count = 0

    for rotation in inputdata:
        direction = str(rotation)[0]
        distance = int(str(rotation)[1:])

        for _ in range(distance):
            if direction == "L":
                pos = (pos - 1 + 100) % 100
            else:
                pos = (pos + 1) % 100

            if count_during and pos == 0:
                zero_count += 1

        if not count_during and pos == 0:
            zero_count += 1

    return zero_count


@utils.time_func
def part1(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    return solve(count_during=False)


@utils.time_func
def part2(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    return solve(count_during=True)


day_func_arguments: utils.DaySettings = utils.DaySettings()

# Fixed test data
inputdata = utils.get_day_data(1, test_data=True, day_settings=day_func_arguments)
assert part1(silent=True) == 3
assert part2(silent=True) == 6
inputdata = utils.get_day_data(1, test_data=False, day_settings=day_func_arguments)
utils.print_result(f"Part 1 answer: {part1()}")
utils.print_result(f"Part 2 answer: {part2()}")
