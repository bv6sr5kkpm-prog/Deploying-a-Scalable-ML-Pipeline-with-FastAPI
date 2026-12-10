import pytest
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from ml.data import apply_label
from ml.model import train_model, compute_model_metrics


def test_apply_labels():
    """
    Test that binary predictions are converted into the correct salary labels.
    """
    assert apply_label(np.array([0])) == "<=50K"
    assert apply_label(np.array([1])) == ">50K"


def test_train_model():
    """
    Test that training returns a Random Forest Classifier.
    """
    X_train = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
    y_train = np.array([0, 0, 1, 1])

    model = train_model(X_train, y_train)

    assert isinstance(model, RandomForestClassifier)


def test_compute_model_metrics():
    """
    Test that the model metrics return the expected values.
    """
    y = np.array([0, 0, 1, 1])
    preds = np.array([0, 1, 1, 1])

    precision, recall, fbeta = compute_model_metrics(y, preds)

    assert precision == pytest.approx(2 / 3)
    assert recall == pytest.approx(1.0)
    assert fbeta == pytest.approx(0.8)
