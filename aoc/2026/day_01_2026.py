from collections import Counter
from math import prod
from typing import cast

import aoc.utils.core as utils

inputdata: list[int] = []  # type: ignore[assignment]

@utils.time_func
def part1(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    commons = [value for value, _ in Counter(inputdata).most_common(3)]
    return prod(commons)


@utils.time_func
def part2(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    commons = [value for value, _ in Counter(inputdata).most_common()[-3:]]
    return prod(commons)


day_func_arguments: utils.DaySettings = utils.DaySettings(
    line_format_func=int
)

# Fixed test data
inputdata = cast(
    list[int], 
    utils.get_day_data(1, test_data=True, day_settings=day_func_arguments)
)
assert part1(silent=True) == 186276
assert part2(silent=True) == 193050

inputdata = cast(
    list[int],
    utils.get_day_data(1, test_data=False, day_settings=day_func_arguments)
)
utils.print_result(f"Part 1 answer: {part1()}")
utils.print_result(f"Part 2 answer: {part2()}")
