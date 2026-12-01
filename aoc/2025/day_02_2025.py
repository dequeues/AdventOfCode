import aoc.utils.core as utils


def is_pattern_repeated(num: int, min_reps: int = 2, max_reps: None | int = 2) -> bool:
    s = str(num)
    length = len(s)

    upper_limit = length + 1 if max_reps is None else max_reps + 1

    for num_reps in range(min_reps, upper_limit):
        if length % num_reps != 0:
            continue

        pattern_len = length // num_reps
        pattern = s[:pattern_len]

        is_match = True

        for i in range(num_reps):
            chunk_start = i * pattern_len
            chunk_end = chunk_start + pattern_len

            if s[chunk_start:chunk_end] != pattern:
                is_match = False
                break

        if is_match:
            return True

    return False


@utils.time_func
def part1(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    total = 0

    for range_str in inputdata:
        if not isinstance(range_str, str):
            continue
        parts: list[str] = range_str.split("-")
        start, end = int(parts[0]), int(parts[1])

        for num in range(start, end + 1):
            if is_pattern_repeated(num, min_reps=2, max_reps=2):
                total += num
    return total


@utils.time_func
def part2(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    total = 0

    for range_str in inputdata:
        if not isinstance(range_str, str):
            continue
        parts: list[str] = range_str.split("-")
        start, end = int(parts[0]), int(parts[1])

        for num in range(start, end + 1):
            if is_pattern_repeated(num, min_reps=2, max_reps=None):
                total += num
    return total


day_func_arguments: utils.DaySettings = utils.DaySettings(split_delimiter=",")

# Fixed test data
inputdata = utils.get_day_data(2, test_data=True, day_settings=day_func_arguments)
assert part1(silent=True) == 1227775554
assert part2(silent=True) == 4174379265

inputdata = utils.get_day_data(2, test_data=False, day_settings=day_func_arguments)
utils.print_result(f"Part 1 answer: {part1()}")
utils.print_result(f"Part 2 answer: {part2()}")
