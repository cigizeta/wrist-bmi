"""Fit the formula and print every result in docs/index.html.

README.md says how to install Python's packages and run it.
The two datasets are in data/, with their sources and licenses.
This script is released under CC0 1.0; the datasets are not.
"""
import pathlib
import warnings

import numpy as np
import rdata
from scipy.optimize import minimize, minimize_scalar

warnings.filterwarnings("ignore")
DATA = pathlib.Path(__file__).parent / "data"
log = np.log


def load(file, name):
    return rdata.read_rda(DATA / file)[name]


def arrays(*columns):
    return [np.asarray(x, dtype=float) for x in columns]


def index(w, h, c, p, q):
    return w / (h ** p * c ** q)


def corr(x, y):
    return np.corrcoef(x, y)[0, 1]


def slope(x, y):
    return np.polyfit(log(x), log(y), 1)[0]


def fit_height(w, h, c):
    """r, s and p = s - r, with the wrist exponent fixed at 1."""
    return slope(h, c), slope(h, w), slope(h, w / c)


def fit_neutral(w, h, c):
    """p, q making the index uncorrelated with both height and wrist."""
    x = np.column_stack([np.ones(len(w)), log(h), log(c)])
    return np.linalg.lstsq(x, log(w), rcond=None)[0][1:]


def fit_fat(w, h, c, fat):
    """p, q maximising the correlation with body fat."""
    return minimize(lambda t: -corr(index(w, h, c, *t), fat),
                    [1.5, 1.0], method="Nelder-Mead").x


def fit_q(w, h, c, fat):
    """q maximising the correlation with body fat, with p fixed at 2."""
    return minimize_scalar(lambda q: -corr(index(w, h, c, 2, q), fat),
                           bounds=(-2, 4), method="bounded").x


def fit_shared(men, women):
    """One p, q for both sexes, maximising the mean of their correlations.

    The correlations stay separate because women carry more fat than men at
    the same index: pooling them would mix that gap with the fit.
    """
    def loss(t):
        return -sum(corr(index(w, h, c, *t), fat)
                    for w, h, c, fat in (men, women)) / 2
    return minimize(loss, [1.5, 1.0], method="Nelder-Mead").x


def interval(f, data, n):
    """95% bootstrap interval, one row per parameter."""
    rng = np.random.default_rng(0)
    size = len(data[0])
    draws = []
    for _ in range(n):
        i = rng.integers(0, size, size)
        draws.append(np.atleast_1d(f(*[x[i] for x in data])))
    return np.percentile(draws, [2.5, 97.5], axis=0).T


def show(label, values, ranges):
    parts = [f"{v:.2f} ({a:.2f} to {b:.2f})"
             for v, (a, b) in zip(np.atleast_1d(values), ranges)]
    print(f"  {label:<34}" + "  ".join(parts))


def interval_both(f, men, women, n=1000):
    """95% bootstrap interval of f(men, women), resampling each sex."""
    rng = np.random.default_rng(0)
    draws = []
    for _ in range(n):
        sample = []
        for data in (men, women):
            i = rng.integers(0, len(data[0]), len(data[0]))
            sample.append([x[i] for x in data])
        draws.append(f(*sample))
    return np.percentile(draws, [2.5, 97.5], axis=0).T


def difference(men, women):
    """Women's p, q minus men's."""
    return fit_fat(*women) - fit_fat(*men)


def compare(men, women, repeats=20, folds=10):
    """Mean held-out correlation, one row per sex: BMI, shared, separate."""
    rng = np.random.default_rng(2)
    rows = []
    for _ in range(repeats):
        fold = [rng.permutation(len(data[0])) % folds for data in (men, women)]
        for j in range(folds):
            train = [[x[f != j] for x in data]
                     for data, f in zip((men, women), fold)]
            test = [[x[f == j] for x in data]
                    for data, f in zip((men, women), fold)]
            shared = fit_shared(*train)
            rows.append([[corr(index(w, h, c, *t), fat)
                          for t in ((2, 0), shared, fit_fat(*own))]
                         for own, (w, h, c, fat) in zip(train, test)])
    return np.mean(rows, axis=0)


def cross_validate(data, fixed=(), repeats=20, folds=10):
    """Mean held-out correlation with body fat; fixed adds pairs to test."""
    rng = np.random.default_rng(1)
    size = len(data[0])
    rows = []
    for _ in range(repeats):
        fold = rng.permutation(size) % folds
        for j in range(folds):
            train = [x[fold != j] for x in data]
            w, h, c, fat = [x[fold == j] for x in data]
            candidates = [(2, 0), (1.5, 1), (2, 1), (1.5, 0.5), (2, 0.5),
                          fit_neutral(*train[:3]), (2, fit_q(*train)),
                          fit_fat(*train), *fixed]
            rows.append([corr(index(w, h, c, *t), fat) for t in candidates])
    return np.mean(rows, axis=0)


def report(name, data, fixed=None):
    """Fit p, q to body fat and test every variant; fixed names more pairs."""
    fixed = fixed or {}
    print(f"\nbest correlation with body fat ({name})")
    show("p, q", fit_fat(*data), interval(fit_fat, data, 1000))
    show("q, with p = 2", fit_q(*data), interval(fit_q, data, 2000))

    w, h, c, y = data
    print(f"\nin sample ({name}): correlation with fat, log height, "
          "log wrist; gain over BMI")
    named = {"BMI": (2, 0), "p=1.5 q=1": (1.5, 1), "p=2 q=1": (2, 1),
             "p=1.5 q=0.5": (1.5, 0.5), "p=2 q=0.5": (2, 0.5),
             "neutral": fit_neutral(w, h, c), "fitted q": (2, fit_q(*data)),
             "fitted p, q": fit_fat(*data), **fixed}
    held_out = cross_validate(data, tuple(fixed.values()))
    for (label, t), cv in zip(named.items(), held_out):
        x = index(w, h, c, *t)
        gain = interval(lambda w, h, c, y: corr(index(w, h, c, *t), y)
                        - corr(w / h ** 2, y), data, 2000)[0]
        print(f"  {label:<12} {corr(x, y):.3f} {corr(log(x), log(h)):+.2f} "
              f"{corr(log(x), log(c)):+.2f}  gain {gain[0]:+.3f} to "
              f"{gain[1]:+.3f}  held out {cv:.3f}")


def main():
    fat = load("fat.rda", "fat")
    anthro = load("Anthro_F.rda", "Anthro_F")

    men = arrays(fat.weight * 0.45359237, fat.height * 0.0254,
                 fat.wrist, fat.siri)
    keep = (men[1] > 1.4) & (men[0] < 140)
    print("excluded men:", int((~keep).sum()))
    men = [x[keep] for x in men]
    women = arrays(anthro.Weight, anthro.Height, anthro.Wrist, anthro.BFat)
    print("\nsmallest and largest: weight, height, wrist, body fat")
    for name, data in (("men, fat", men), ("women, Anthro_F", women)):
        print(f"  {name:<18}" + "  ".join(
            f"{x.min():.2f} to {x.max():.2f}" for x in data))
    groups = {"men, fat": men[:3], "women, Anthro_F": women[:3]}

    print("\nq = 1, neutral to height: r, s, p")
    for name, data in groups.items():
        show(f"{name} (n={len(data[0])})", fit_height(*data),
             interval(fit_height, data, 4000))

    print("\nneutral to height and wrist: p, q")
    for name, data in groups.items():
        show(name, fit_neutral(*data), interval(fit_neutral, data, 4000))

    # Each sex's exponents never saw the other, so this tests them on new people.
    report("men, fat", men, {"women's p, q": fit_fat(*women)})
    report("women, Anthro_F", women, {"men's p, q": fit_fat(*men)})

    print("\nmen and women together")
    shared = fit_shared(men, women)
    show("shared p, q", shared, interval_both(fit_shared, men, women))
    show("women's p, q minus men's", difference(men, women),
         interval_both(difference, men, women))

    print("  in sample: BMI, shared p, q; gain over BMI")
    for name, data in (("men", men), ("women", women)):
        w, h, c, y = data
        gain = interval(lambda w, h, c, y: corr(index(w, h, c, *shared), y)
                        - corr(w / h ** 2, y), data, 2000)[0]
        print(f"    {name:<8}{corr(w / h ** 2, y):.3f} "
              f"{corr(index(w, h, c, *shared), y):.3f}  "
              f"gain {gain[0]:+.3f} to {gain[1]:+.3f}")
    print("  held out: BMI, shared p, q, separate p, q")
    for name, row in zip(("men", "women"), compare(men, women)):
        print(f"    {name:<8}" + " ".join(f"{x:.3f}" for x in row))

    print("\nmean height, wrist")
    for name, (_, h, c) in groups.items():
        print(f"  {name:<18}{h.mean():.3f} {c.mean():.2f}")

    # From here on, everything is rounded as published, so that readers can
    # repeat the sums by hand.
    typical = {name: (round(h.mean(), 2), round(c.mean(), 1))
               for name, (_, h, c) in groups.items()}

    print("\none set of constants for each sex: typical height, wrist; p, q, k")
    for name, data in (("men, fat", men), ("women, Anthro_F", women)):
        height, wrist = typical[name]
        p, q = (round(x, 2) for x in fit_fat(*data))
        print(f"  {name:<18}{height:.2f} {wrist:.1f}  {p:.2f} {q:.2f} "
              f"{height ** (p - 2) * wrist ** q:.2f}")

    # The reference body is halfway between the two sexes, so that neither
    # counts more because its dataset is larger.
    height = round(np.mean([h.mean() for _, h, _ in groups.values()]), 2)
    wrist = round(np.mean([c.mean() for _, _, c in groups.values()]), 1)
    p, q = (round(x, 2) for x in shared)
    k = round(height ** (p - 2) * wrist ** q, 2)
    print("\none set for everyone: reference height, wrist; p, q, k")
    print(f"  {height:.2f} {wrist:.1f}  {p:.2f} {q:.2f} {k:.2f}")
    print("  index and BMI of 70 kg, 1.75 m, wrist 18 cm: "
          f"{k * index(70, 1.75, 18, p, q):.2f} {70 / 1.75 ** 2:.2f}")
    print("  index of the typical body of each sex, at a BMI of 25")
    for name, (h, c) in typical.items():
        print(f"    {name:<18}{k * index(25 * h ** 2, h, c, p, q):.2f}")


if __name__ == "__main__":
    main()
