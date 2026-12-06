"""etl.py
"""

import pandas as pd
import numpy as  np
import re

def run_etl():
    return

def parse_model_name(data):

    remove_digits = str.maketrans('', '', '0123456789.')
    data = data.assign(
        model_nodigit = lambda d: d.model.apply(
            lambda x: x.translate(remove_digits)),
        model_family = lambda d: d.model_nodigit.apply(
            lambda x: x.split('-')[0]),
        model_name1 = lambda d: d.model_nodigit.apply(
            lambda x: x.split('-')[1]),
        model_name2 = lambda d: d.model_nodigit.apply(
            lambda x: x.split('-')[-1]),
        model_name = lambda d: np.where(
            d.model_name1.apply(
                lambda x: len(x)
                ) > 0, d.model_name1, d.model_name2
            ),
        model_version = lambda d: d.model.apply(
            lambda x: re.sub(r'[^0-9.]', '', x)
            ),
        ).drop(["model_nodigit", "model_name1", "model_name2"], axis=1)

    return data

if __name__ == "__main__":


    train = pd.read_csv('train.csv', index_col=False)
    print(parse_model_name(train).model) #loc[lambda d: d.model_family =="claude"])


