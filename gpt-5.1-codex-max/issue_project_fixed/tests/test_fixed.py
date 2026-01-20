"""High-signal tests that validate PrettyTable formatting options are applied."""

from textwrap import dedent


def test_formatting_applies_to_known_columns(city_table_factory):
    """Verify per-column formatting uses valid column names and affects output."""
    baseline = city_table_factory().get_string()

    formatted = city_table_factory()
    formatted.align["City name"] = "l"
    formatted.int_format["Population"] = "08"
    formatted.float_format["Annual Rainfall"] = "0.2"

    formatted_output = formatted.get_string()
    assert formatted_output != baseline

    expected = dedent(
        """
        +-----------+------+------------+-----------------+
        | City name | Area | Population | Annual Rainfall |
        +-----------+------+------------+-----------------+
        | Adelaide  | 1295 |  01158259  |      600.50     |
        | Brisbane  | 5905 |  01857594  |     1146.40     |
        | Darwin    | 112  |  00120900  |     1714.70     |
        | Hobart    | 1357 |  00205556  |      619.50     |
        | Sydney    | 2058 |  04336374  |     1214.80     |
        | Melbourne | 1566 |  03806092  |      646.90     |
        | Perth     | 5386 |  01554769  |      869.40     |
        +-----------+------+------------+-----------------+
        """
    ).strip("\n")

    assert formatted_output == expected
    assert "600.50" in formatted_output  # float formatting adds trailing zero
    assert "01158259" in formatted_output  # int formatting adds padding


def test_global_format_shortcuts_apply(city_table_factory):
    """Use dictionary-style assignment and global setters together."""
    table = city_table_factory()

    table.align = "l"  # broadcast alignment to all columns
    table.int_format = "07"  # apply to both int columns
    table.float_format = "0.1"  # apply to rainfall floats

    output = table.get_string()
    expected = dedent(
        """
        +-----------+---------+------------+-----------------+
        | City name | Area    | Population | Annual Rainfall |
        +-----------+---------+------------+-----------------+
        | Adelaide  | 0001295 | 1158259    | 600.5           |
        | Brisbane  | 0005905 | 1857594    | 1146.4          |
        | Darwin    | 0000112 | 0120900    | 1714.7          |
        | Hobart    | 0001357 | 0205556    | 619.5           |
        | Sydney    | 0002058 | 4336374    | 1214.8          |
        | Melbourne | 0001566 | 3806092    | 646.9           |
        | Perth     | 0005386 | 1554769    | 869.4           |
        +-----------+---------+------------+-----------------+
        """
    ).strip("\n")

    assert output == expected
    assert "0002058" in output and "0120900" in output
