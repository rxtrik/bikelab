import pytest

from app.services.drivetrain import (
    calculate_cadence,
    calculate_development,
    calculate_gear_range,
    calculate_gear_ratio,
    calculate_speed,
    calculate_wheel_circumference,
)


@pytest.mark.parametrize(
    "chainring, sprocket, expected_ratio",
    [
        (46, 10, 4.6),
        (46, 52, 0.8846153846153846),
        (40, 20, 2.0),
        (50, 25, 2.0),
        (32, 32, 1.0),
        (52, 11, 4.7272727272727275),
        (34, 50, 0.68),
        (1, 1, 1.0),
    ],
)
def test_gear_ratio(chainring: int, sprocket: int, expected_ratio: float) -> None:
    actual_ratio = calculate_gear_ratio(chainring, sprocket)
    assert actual_ratio == pytest.approx(expected_ratio)


@pytest.mark.parametrize(
    "smallest_sprocket, largest_sprocket, expected_range",
    [(10, 52, 520.0), (10, 51, 510.0), (11, 34, 309.090909), (11, 42, 381.818182), (20, 20, 100.0)],
)
def test_gear_range(smallest_sprocket: int, largest_sprocket: int, expected_range: float) -> None:
    actual_range = calculate_gear_range(smallest_sprocket, largest_sprocket)
    assert actual_range == pytest.approx(expected_range)


@pytest.mark.parametrize(
    "gear_ratio, wheel_circumference, expected_development",
    [
        (2.0, 2100.0, 4.2),
        (4.6, 2161.0, 9.9406),
        (1.0, 2000.0, 2.0),
        (0.5, 2200.0, 1.1),
        (3.5, 2100.0, 7.35),
    ],
)
def test_development(gear_ratio: float, wheel_circumference: float, expected_development: float) -> None:
    actual_development = calculate_development(gear_ratio, wheel_circumference)
    assert actual_development == pytest.approx(expected_development)


@pytest.mark.parametrize(
    "development, cadence, expected_speed",
    [
        (8.0, 0, 0.0),
        (8.0, 120, 57.6),
        (10.0, 100, 60.0),
        (5.0, 60, 18.0),
        (9.9425, 90, 53.6895),
    ],
)
def test_speed(development: float, cadence: int, expected_speed: float) -> None:
    actual_speed = calculate_speed(development, cadence)
    assert actual_speed == pytest.approx(expected_speed)


@pytest.mark.parametrize(
    "rim_diameter, tire_width, expected_circumference",
    [
        (622, 33, 2161.41574567),
        (622, 28, 2129.999819),
        (622, 40, 2205.398043),
        (584, 47, 2129.999819),
        (622, 25, 2111.150263),
    ],
)
def test_wheel_circumference(rim_diameter: int, tire_width: int, expected_circumference: float) -> None:
    actual_circumference = calculate_wheel_circumference(rim_diameter, tire_width)
    assert actual_circumference == pytest.approx(expected_circumference)


@pytest.mark.parametrize(
    "speed, development, expected_cadence",
    [
        (0, 8.0, 0.0),
        (25.0, 8.0, 52.083333333333336),
        (60, 10.0, 100.0),
        (18.0, 5, 60.0),
        (30.0, 5, 100.0),
    ],
)
def test_cadence(speed: float, development: float, expected_cadence: float) -> None:
    actual_cadence = calculate_cadence(speed, development)
    assert actual_cadence == pytest.approx(expected_cadence)


@pytest.mark.parametrize("development, cadence", [(8.0, 90), (5.0, 60), (10.0, 120), (9.9425, 100), (4.0, 0)])
def test_speed_cadence_round_trip(development: float, cadence: int) -> None:

    actual_speed = calculate_speed(development, cadence)

    actual_cadence = calculate_cadence(actual_speed, development)
    assert actual_cadence == pytest.approx(cadence)


@pytest.mark.parametrize(
    "chainring, sprocket, expected_exception",
    [
        (46, 0, ValueError),
        (0, 10, ValueError),
        (-46, 10, ValueError),
        (46, -10, ValueError),
        (0, 0, ValueError),
        (-46, -10, ValueError),
    ],
)
def test_gear_ratio_invalid(chainring: int, sprocket: int, expected_exception: type[Exception]) -> None:
    with pytest.raises(expected_exception):
        calculate_gear_ratio(chainring, sprocket)


@pytest.mark.parametrize(
    "smallest_sprocket, largest_sprocket, expected_exception",
    [
        (52, 10, ValueError),
        (0, 52, ValueError),
        (-10, 52, ValueError),
        (10, 0, ValueError),
    ],
)
def test_gear_range_invalid(smallest_sprocket: int, largest_sprocket: int, expected_exception: type[Exception]) -> None:
    with pytest.raises(expected_exception):
        calculate_gear_range(smallest_sprocket, largest_sprocket)


@pytest.mark.parametrize(
    "rim_diameter, tire_width, expected_exception",
    [
        (622, -33, ValueError),
        (0, 33, ValueError),
        (-622, 33, ValueError),
        (622, 0, ValueError),
    ],
)
def test_wheel_circumference_invalid(rim_diameter: int, tire_width: int, expected_exception: type[Exception]) -> None:
    with pytest.raises(expected_exception):
        calculate_wheel_circumference(rim_diameter, tire_width)


@pytest.mark.parametrize(
    "gear_ratio, wheel_circumference, expected_exception",
    [
        (0.0, 2100.0, ValueError),
        (-2.0, 2100.0, ValueError),
        (2.0, 0.0, ValueError),
        (2.0, -2100.0, ValueError),
    ],
)
def test_development_invalid(
    gear_ratio: float, wheel_circumference: float, expected_exception: type[Exception]
) -> None:
    with pytest.raises(expected_exception):
        calculate_development(gear_ratio, wheel_circumference)


@pytest.mark.parametrize(
    "development, cadence, expected_exception",
    [
        (8, -90, ValueError),
        (0, 90, ValueError),
        (-8.0, 90, ValueError),
        (-8.0, -90, ValueError),
    ],
)
def test_speed_invalid(development: float, cadence: int, expected_exception: type[Exception]) -> None:
    with pytest.raises(expected_exception):
        calculate_speed(development, cadence)


@pytest.mark.parametrize(
    "speed, development, expected_exception",
    [
        (25.0, 0.0, ValueError),
        (-25, 8, ValueError),
        (25, -8.0, ValueError),
        (-25.0, -8.0, ValueError),
    ],
)
def test_cadence_invalid(speed: float, development: float, expected_exception: type[Exception]) -> None:
    with pytest.raises(expected_exception):
        calculate_cadence(speed, development)
