from ml.detector import detector


def test_detector():

    features = [10, 2]

    result = detector.predict(features)

    assert result in [-1, 1]

    print(
        "Detector Test Passed"
    )


if __name__ == "__main__":

    test_detector()