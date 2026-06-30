import pandas as pd

def store_feedback(

    features,

    attack_detected

):

    row = list(features)

    row.append(attack_detected)

    df = pd.DataFrame([row])

    df.to_csv(

        "datasets/feedback.csv",

        mode="a",

        header=False,

        index=False

    )