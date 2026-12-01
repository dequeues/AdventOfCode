import aoc.utils.core as utils


def get_largest_joltage_in_bank(bank: str) -> str:
    top_two = sorted(set(bank), reverse=True)[:2]
    return "".join(sorted(top_two, key=bank.index))


@utils.time_func
def part1(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    for bank in inputdata:
        print(
            f"Bank: {bank} -> Largest joltage adapters: {get_largest_joltage_in_bank(bank)}"
        )
    return 0


@utils.time_func
def part2(*args: str, **kwargs: int) -> int:  # pylint: disable=unused-argument # pyright: ignore[reportUnusedParameter]
    return 0


day_func_arguments: utils.DaySettings = utils.DaySettings()

# Fixed test data
inputdata = utils.get_day_data(3, test_data=True, day_settings=day_func_arguments)
assert part1(silent=True) == 186276
assert part2(silent=True) == 0

inputdata = utils.get_day_data(3, test_data=False, day_settings=day_func_arguments)
utils.print_result(f"Part 1 answer: {part1()}")
utils.print_result(f"Part 2 answer: {part2()}")
utils.print_result(f"Part 2 answer: {part2()}")
