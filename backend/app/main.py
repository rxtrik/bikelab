from app.services.drivetrain import (
    calculate_cadence,
    calculate_development,
    calculate_gear_range,
    calculate_gear_ratio,
    calculate_speed,
    calculate_wheel_circumference,
)

LOW_CADENCE = 60
HIGH_CADENCE = 120


def main() -> None:
    chainring = 46
    smallest_sprocket = 10
    largest_sprocket = 52
    rim_diameter = 622  # in millimeters (700c)
    tire_width = 33  # in millimeters
    highest_ratio = calculate_gear_ratio(chainring, smallest_sprocket)
    lowest_ratio = calculate_gear_ratio(chainring, largest_sprocket)

    gear_range = calculate_gear_range(smallest_sprocket, largest_sprocket)
    wheel_circumference = calculate_wheel_circumference(rim_diameter, tire_width)
    development_high = calculate_development(highest_ratio, wheel_circumference)
    development_low = calculate_development(lowest_ratio, wheel_circumference)
    speed_high = calculate_speed(development_high, HIGH_CADENCE)
    speed_low = calculate_speed(development_low, LOW_CADENCE)
    cadence_high = calculate_cadence(speed_high, development_high)
    cadence_low = calculate_cadence(speed_low, development_low)

    print("================================")
    print("     BIKELAB - DRIVETRAIN")
    print("================================")
    print(f"Chainring:          {chainring}T")
    print(f"Cassette:           {smallest_sprocket}-{largest_sprocket}T")
    print(f"Highest gear ratio: {highest_ratio:.3f}")
    print(f"Lowest gear ratio:  {lowest_ratio:.3f}")
    print(f"Gear range:         {gear_range:.0f}%")
    print(f"Wheel circumference: {wheel_circumference:.1f} mm")
    print(f"Development (high): {development_high:.2f} m")
    print(f"Development (low):  {development_low:.2f} m")
    print(f"Speed (high, {HIGH_CADENCE} RPM):       {speed_high:.2f} km/h")
    print(f"Speed (low, {LOW_CADENCE} RPM):        {speed_low:.2f} km/h")
    print(f"Cadence (high speed {speed_high:.2f} km/h):     {cadence_high:.2f} RPM")
    print(f"Cadence (low speed {speed_low:.2f} km/h):      {cadence_low:.2f} RPM")
    print("================================")


if __name__ == "__main__":
    main()
