"""features.py

module colecting feature transforms for labeled text data.
"""

import numpy as np


def get_term_lengths(texts: list[str]) -> np.ndarray:
    """builds a padded array of term lengths
    by document, where each row is a document
    and each column is a term position.
    right pads to the shape of the longest
    document.
    """

    listArrays: list[np.ndarray] = [
        np.array(
            [len(e) for e in t.split(" ")]
            )
        for t in texts
        ]
    maxLen = np.max([e.shape[0] for e in listArrays])

    padded = np.vstack([
        np.pad(e, (0, maxLen - len(e)),
               mode='constant',
               constant_values=0)
        for e in listArrays
        ])

    return padded


def get_prop_len(lenArray: np.ndarray, cutoff: int,) -> np.ndarray:
    """measures the proportion of terms in the document
    with a length greater than cutoff. accepts a padded
    lenArray and returns a 1D array of proportions.
    """

    check_condition = lambda x: np.sum(
        np.where(lenArray > x, 1, 0),
        axis=1)

    cond = check(cutoff)
    prop = check(0)
    proparray = cond/prop

    return proparray


def get_len_distribution(num_splines: int = 4):
    """function to create a fixed with kernel
    representation of the distribution of term lengths
    within a document. splits the text into num_splines
    groups and gets the summary term length at each spline.
    """
    return

def smooth_len_kernel():
    pass




if __name__ == "__main__":

    demo_texts = [
        "the cat jumped over the fence",
        "the cow jumped over the glistening glowing moon",
        "I love numpy",
        ]

    termLengths = get_term_lengths(demo_texts)
    print(get_prop_len(termLengths, cutoff=3))



