from itertools import combinations, permutations
from math import comb


def check_cut_gram():
    for width in range(2, 81):
        def scaled_entry(left, right):
            return width * min(left, right) - left * right

        for left in range(1, width):
            for right in range(1, width):
                second_difference = (2 * scaled_entry(left, right)
                                     - scaled_entry(left, right - 1)
                                     - scaled_entry(left, right + 1))
                assert second_difference == width * (left == right)
        weights = [2 * column + 1 - width for column in range(width)]
        assert sum(weights) == 0
        assert 3 * sum(weight**2 for weight in weights) == width * (width**2 - 1)
        assert 30 * sum((cut * (width - cut))**2 for cut in range(1, width)) == width * (width**4 - 1)
    print('Cut Gram inverse and Rayleigh quotient identities: widths 2–80.')


def check_cut_energy():
    count = 0
    for width in range(2, 8):
        weights = tuple(2 * index + 1 - width for index in range(width))
        pairs = tuple(combinations(range(width), 2))
        for row in permutations(range(width)):
            pair_energy = -2 * sum(weights[left] * weights[right] *
                                   abs(row[left] - row[right]) for left, right in pairs)
            cut_energy = 2 * sum(sum(weights[index] for index in range(width)
                                     if row[index] < cut)**2 for cut in range(1, width))
            assert pair_energy == cut_energy
            count += 1
    print(f'Cut energy identity: {count} row permutations, widths 2–7.')


def check_missing_columns():
    count = 0
    for width in range(2, 13):
        columns = tuple(range(width))
        squares = [int(2 * column + 1 - width)**2 for column in columns]
        degree = [sum(abs(column - other) for other in columns) for column in columns]
        for height in range(1, width + 1):
            for present in combinations(columns, height):
                defect_times_twelve = 12 * sum(degree[column] for column in present) - 4 * height * (width**2 - 1)
                missing_term = (width - height) * (width**2 - 1) - 3 * sum(
                    squares[column] for column in columns if column not in present)
                assert defect_times_twelve == missing_term
                count += 1
    width = 8
    assert min(comb(left, 2) + comb(width - left, 2) for left in range(width + 1)) == 12
    for missing in combinations(range(width), 2):
        extreme = sum(column in (0, width - 1) for column in missing)
        if extreme:
            four_times_defect = 42 - sum((2 * column + 1 - width)**2 for column in missing)
            assert four_times_defect <= -8 * extreme
    print(f'Degree defect identity: {count} occupied-column sets, widths 2–12.')
    print('Eight-column parity counts and extreme-column inequalities: exact.')


if __name__ == '__main__':
    check_cut_gram()
    check_cut_energy()
    check_missing_columns()
