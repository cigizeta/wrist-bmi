# A general formula and a first calibration

The project presents the formula with variables:

```
I = k * W / (H^p * C^q)
```

The constants k, p and q are then our own calibration on the small open datasets we found. The note
says so as a limit, and invites people with larger datasets, perhaps collected for this purpose, to
recalibrate the formula.

## Data

The repository holds a copy of each dataset in `data/`, with its source and license.

- `fat` (faraway): 250 men, body fat from underwater weighing.
- `Anthro_F` (LSTbook): 184 women aged 18 to 25, body fat from underwater weighing. A convenience
  sample, mostly Caucasian. Source: Johnson (2021), doi 10.1080/26939169.2021.1971585.

We dropped the first version's third dataset, `body` (gclus), because it has no body fat. The
women's reference body, which sets their k, must now come from `Anthro_F`.

The men and women with body fat differ in age as well as sex, so a difference between their
exponents cannot be pinned on sex alone.

## Steps

1. Claude extends `fit.py`: the women get the same analysis as the men, and a new section compares
   shared exponents with separate ones on people held out of the fit. The men's analysis does not
   change, so its numbers must match the ones already in `README.md`.
2. The developer runs `fit.py` and pastes the output.
3. Claude checks the men's numbers against `README.md`, and the women's ranges for recording errors.
4. Together, choose shared or separate exponents. Separate ones must predict clearly better on
   held-out people; otherwise the simpler shared pair wins. **Decided: one formula for everyone**,
   with one k, one p and one q. The reference body behind k is halfway between the typical man and
   the typical woman. The calculator uses this formula only: no sex, no sliders. `README.md` tells
   the story in order: a set of constants for each sex, its small gain, then one set for both, and
   why we prefer it:
   - k only sets the scale, so one k costs no accuracy within either sex;
   - the same body gets the same number, as with BMI;
   - separate pairs predict no better on held-out people;
   - the intervals of the differences between the sexes include zero;
   - the data differ in age as well as sex, so separate pairs would claim too much;
   - against it: Feng et al. found different height exponents for men and women, so a larger dataset
     may well separate them.
5. Claude updates `README.md`, `docs/index.html` and `CLAUDE.md`:
   - the formula appears with variables first, and the fitted constants after it, in a table;
   - the calculator uses the final formula, with nothing to adjust;
   - the limits say that the datasets are small, and that the women are young;
   - an invitation to recalibrate says which columns a dataset needs, warns against body fat
     estimated from height and weight, as impedance scales do, and points to `fit.py`.
