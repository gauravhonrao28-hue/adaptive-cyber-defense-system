import joblib
import pandas as pd

from config import MODEL_PATH


class Detector:

    def __init__(self):

        self.model = None

        self.load_model()

    def load_model(self):

        try:

            self.model = joblib.load(
                MODEL_PATH
            )

            print(
                "[INFO] Model Loaded"
            )

        except Exception as e:

            print(
                f"[ERROR] {e}"
            )

    def predict(

        self,

        features

    ):

        if self.model is None:

            return 1

        try:

            df = pd.DataFrame(

                [features],

                columns=[

                    "requests",

                    "failed_logins"

                ]

            )

            prediction = (
                self.model.predict(df)
            )

            return int(
                prediction[0]
            )

        except Exception as e:

            print(
                f"[ERROR] {e}"
            )

            return 1


detector = Detector()