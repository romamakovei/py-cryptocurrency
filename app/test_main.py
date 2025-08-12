from unittest import mock
import pytest
import app.main as main


@pytest.mark.parametrize(
    "current_rate, random_choice_value, random_random_value, expected_result",
    [
        (1.0, "increase", 0.4, "Buy more cryptocurrency"),
        (1.0, "increase", 0.952, "Do nothing"),
        (1.0, "decrease", 0.95, "Do nothing"),
        (2.0, "decrease", 0.4, "Sell all your cryptocurrency"),
    ],
    ids=[
        "'Buy more cryptocurrency' if predicted exchange rate is more than 5% higher than the current.",
        "'Do nothing' if predicted exchange rate is exactly 5% higher than the current.",
        "'Do nothing' if predicted exchange rate is exactly 5% lower than the current.",
        "'Sell all your cryptocurrency' if predicted exchange rate is more than 5% lower than the current.",
    ],
)
@mock.patch("random.choice")
@mock.patch("random.random")
def test_cryptocurrency_action(
    mock_random,
    mock_choice,
    current_rate,
    random_choice_value,
    random_random_value,
    expected_result,
):
    mock_choice.return_value = random_choice_value
    mock_random.return_value = random_random_value
    result = main.cryptocurrency_action(current_rate)
    assert result == expected_result
    mock_choice.assert_called_once()
    mock_random.assert_called_once()
