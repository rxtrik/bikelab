import math as m

MINUTES_PER_HOUR = 60
METERS_PER_KILOMETER = 1000
MILLIMETERS_PER_METER = 1000


def calculate_gear_ratio(chainring_teeth: int, sprocket_teeth: int) -> float:
    """Calculate the gear ratio for a bicycle drivetrain.

    Args:
        chainring_teeth: Number of teeth on the front chainring.
        sprocket_teeth: Number of teeth on the rear sprocket.

    Returns:
        The calculated gear ratio.

    Raises:
        ValueError: If either tooth count is not positive.
    """
    if chainring_teeth <= 0 or sprocket_teeth <= 0:
        raise ValueError("Tooth counts must be greater than zero.")

    return chainring_teeth / sprocket_teeth


def calculate_gear_range(smallest_sprocket: int, largest_sprocket: int) -> float:
    """Calculate the cassette gear range as a percentage.

    Args:
        smallest_sprocket: Tooth count of the smallest sprocket.
        largest_sprocket: Tooth count of the largest sprocket.

    Returns:
        The cassette gear range as a percentage.

    Raises:
        ValueError: If sprocket sizes are invalid.
    """
    if smallest_sprocket <= 0 or largest_sprocket <= 0:
        raise ValueError("Sprocket sizes must be greater than zero.")

    if smallest_sprocket > largest_sprocket:
        raise ValueError("Smallest sprocket cannot exceed largest sprocket.")

    return (largest_sprocket / smallest_sprocket) * 100


def calculate_wheel_circumference(rim_diameter: int, tire_width: float) -> float:
    """Estimate the wheel circumference based on rim diameter and tire width.

    Args:
        rim_diameter: Diameter of the rim in millimeters.
        tire_width: Width of the tire in millimeters.

    Returns:
        The wheel circumference in millimeters.

    Raises:
        ValueError: If rim diameter or tire width is not positive.
    """

    if rim_diameter <= 0 or tire_width <= 0:
        raise ValueError("Rim diameter and tire width must be greater than zero.")

    wheel_diameter = rim_diameter + 2 * tire_width
    return m.pi * wheel_diameter


def calculate_development(gear_ratio: float, wheel_circumference: float) -> float:
    """Calculate the development (distance traveled per pedal revolution).

    Args:
        gear_ratio: The gear ratio of the drivetrain.
        wheel_circumference: The circumference of the wheel in millimeters.

    Returns:
        The development in meters.

    Raises:
        ValueError: If gear ratio or wheel circumference is not positive.
    """
    if gear_ratio <= 0 or wheel_circumference <= 0:
        raise ValueError("Gear ratio and wheel circumference must be greater than zero.")

    return gear_ratio * wheel_circumference / MILLIMETERS_PER_METER


def calculate_speed(development: float, cadence: float) -> float:
    """Calculate the speed of the bicycle based on development and cadence.

    Args:
        development: The development in meters.
        cadence: The cadence in revolutions per minute (RPM).

    Returns:
        The speed in kilometers per hour.

    Raises:
        ValueError: If development is not positive or cadence is negative.
    """
    if development <= 0 or cadence < 0:
        raise ValueError("Development must be greater than zero and cadence must be a non-negative number.")

    return development * cadence * MINUTES_PER_HOUR / METERS_PER_KILOMETER


def calculate_cadence(speed: float, development: float) -> float:
    """Calculate the cadence of the bicycle based on speed and development.

    Args:
        speed: The speed of the bicycle in kilometers per hour.
        development: The development in meters.

    Returns:
        The cadence in revolutions per minute (RPM).

    Raises:
        ValueError: If speed is non-positive or development is not positive.
    """
    if speed <= 0 or development <= 0:
        raise ValueError("Speed must be positive and development must be greater than zero.")

    return METERS_PER_KILOMETER * speed / (development * MINUTES_PER_HOUR)
