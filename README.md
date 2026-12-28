# BMI with a wrist

A new formula that generalizes the body mass index. It takes into account the circumference of the wrist, in addition to weight and height:

    I = 3.35 * W / (H^1.73 * C^0.48)

W is weight in kg, H is height in m, C is wrist circumference in cm.

**[Read the essay and try the calculator](https://cigizeta.github.io/wrist-bmi/).** The page explains the formula, the data, the method, the results and their limits.

## Contents

- `docs/`: the page.
- `fit.py`: the script that fits the constants and prints every result, including variants that the page only mentions.
- `data/`: the two datasets, with their [sources and licenses](data/README.md).

## Running the script

You need [Python 3](https://www.python.org/downloads/). From the root of the repository, create a virtual environment:

    python -m venv .venv

Activate it, with the command for your system:

    source .venv/Scripts/activate    # Windows, Git Bash
    .venv\Scripts\Activate.ps1       # Windows, PowerShell
    source .venv/bin/activate        # Linux, macOS

Install the packages and run the script:

    pip install numpy scipy pandas rdata
    python fit.py

## License

[CC0 1.0](LICENSE), except for the datasets in `data/`, which [keep their own licenses](data/README.md). The men's data are for non-commercial use only.
