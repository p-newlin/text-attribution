"""features.py

module colecting feature transforms for labeled text data.
"""

import numpy as np

def get_term_lengths(texts: list[str]) -> np.ndarray:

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


if __name__ == "__main__":

    demo_texts = [
        "the cat jumped over the fence",
        "the cow jumped over the glistening glowing moon",
        "I love numpy",
        ]
    termLengths = get_term_lengths(demo_texts)

    print(termLengths)



