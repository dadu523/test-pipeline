"""Utility functions for workout calorie calculations."""

CALORIE_BURN_FACTOR = 0.08


def calculate_workout_calories(weight_kg: float, duration_min: float, intensity: int) -> float:
    """Calculate estimated calories burned during a workout.

    Args:
        weight_kg: Body weight in kilograms.
        duration_min: Workout duration in minutes.
        intensity: Workout intensity on a scale from 1 to 5.

    Returns:
        Estimated calories burned.

    Raises:
        ValueError: If `weight_kg` is less than or equal to 0.
        ValueError: If `duration_min` is less than or equal to 0.
        ValueError: If `intensity` is outside the range 1-5.
    """
    if weight_kg <= 0:
        raise ValueError("weight_kg must be greater than 0")
    if duration_min <= 0:
        raise ValueError("duration_min must be greater than 0")
    if not 1 <= intensity <= 5:
        raise ValueError("intensity must be between 1 and 5")

    calories = weight_kg * duration_min * intensity * CALORIE_BURN_FACTOR
    return round(calories, 2)


def test_calculate_workout_calories() -> None:
    """Verify the standard calorie calculation result."""
    calories = calculate_workout_calories(weight_kg=70.0, duration_min=30.0, intensity=3)
    assert calories == 504.0


def test_calculate_workout_calories_intensity_boundary_low() -> None:
    """Verify lower bound intensity value (1)."""
    calories = calculate_workout_calories(weight_kg=70.0, duration_min=30.0, intensity=1)
    assert calories == 168.0


def test_calculate_workout_calories_intensity_boundary_high() -> None:
    """Verify upper bound intensity value (5)."""
    calories = calculate_workout_calories(weight_kg=70.0, duration_min=30.0, intensity=5)
    assert calories == 840.0


def test_calculate_workout_calories_rounds_to_two_decimals() -> None:
    """Ensure results are rounded to two decimal places."""
    calories = calculate_workout_calories(weight_kg=65.5, duration_min=47.3, intensity=4)
    assert calories == 991.41


def test_calculate_workout_calories_invalid_weight_or_duration_raises() -> None:
    """Verify invalid weight or duration inputs raise ValueError."""
    import pytest

    invalid_inputs = [(-70.0, 30.0), (70.0, -30.0), (0.0, 30.0), (70.0, 0.0)]
    for weight_kg, duration_min in invalid_inputs:
        with pytest.raises(ValueError):
            calculate_workout_calories(weight_kg=weight_kg, duration_min=duration_min, intensity=3)


def test_calculate_workout_calories_invalid_intensity_raises() -> None:
    """Verify invalid intensity values raise ValueError."""
    import pytest

    for intensity in [0, 6]:
        with pytest.raises(ValueError):
            calculate_workout_calories(weight_kg=70.0, duration_min=30.0, intensity=intensity)
