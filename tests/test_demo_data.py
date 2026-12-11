from dashboard.demo_data import get_demo_data


def test_demo_data_contains_all_assets():
    summary, predictions = get_demo_data()

    assert len(summary) == 10
    assert len(predictions) == 10


def test_demo_data_has_required_columns():
    summary, predictions = get_demo_data()

    assert "ticker" in summary.columns
    assert "latest_price" in summary.columns
    assert "support_20d" in summary.columns
    assert "resistance_20d" in summary.columns

    assert "predicted_direction" in predictions.columns
    assert "probability_up" in predictions.columns


def test_demo_data_is_clearly_labelled():
    summary, predictions = get_demo_data()

    assert (summary["latest_date"] == "DEMO").all()
    assert (predictions["prediction_type"] == "SIMULATED DEMO").all()