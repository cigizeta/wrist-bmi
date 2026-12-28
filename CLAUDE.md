# CLAUDE.md -- BMI with a wrist

**BMI with a wrist** is a short research note with a web calculator. It adds wrist circumference, a
cheap measure of frame size, to the body mass index. The formula, with its variables, is the
proposal; our constants are a first calibration on small datasets, which others are invited to redo:

```
I = k * W / (H^p * C^q)
```

- `W` is weight in kg, `H` is height in **m**, `C` is wrist circumference in **cm**. The calculator
  also takes US units (lb, ft, in), and decimals with a point or a comma.
- The final formula has one set of constants for everyone: `k = 3.35`, `p = 1.73`, `q = 0.48`. The
  calculator uses it alone, with no sex to choose and no constants to adjust.
- `p` and `q` maximize the average of the men's and the women's correlations with body fat, on 250
  men and 184 women.
- `k` is not fitted: it only sets the scale, so that a reference body, halfway between the average man
  and the average woman, gets its ordinary BMI.

## Files

- `README.md`: a short introduction to the repository, with how to run `fit.py`. It never repeats the
  essay: it points to the page.
- `fit.py`: the Python script that reads the datasets and prints the essay's numbers.
- `data/`: unmodified copies of the two datasets, one for men and one for women. `data/README.md`
  cites each one's source, license and conditions, and `data/GPL-2.txt` is the license the men's
  data needs.
- `LICENSE`: CC0 1.0, for everything except `data/`.
- `docs/index.html`: the essay and the calculator, one self-contained page, with the data, method,
  results, limits and earlier work. It links to `fit.py` and `data/` on GitHub, and shares its palette, layout and footer with the developer's page,
  `https://cigizeta.github.io/`, which links to it. Its footer must show the date of publication.
  It must work on desktop and on phones: no horizontal scrolling, links and controls at least 44px
  tall.
- `docs/icon.svg`: the project's icon, which the page uses as its tab icon. The developer's page
  carries a copy: when the icon changes, change it there too.
- `docs/.nojekyll`: an empty file that makes GitHub publish `docs/` as it is.

GitHub Pages serves `docs/` from `main`, and everything in that folder becomes public on the site:
put only the site's own files there.

## Numbers come from fit.py

- **Never write a result that `fit.py` did not print**, and never adjust one by hand. Claude cannot
  run the script: it gives the developer the command, and works from the pasted output.
- `docs/index.html` states the constants and correlations in the text, the tables and the script's
  `index` function, and `README.md` repeats the final formula. When a number changes, change every
  copy.
- Every dataset that `fit.py` uses is committed in `data/`, unmodified, once its license allows it.
  `data/README.md` cites its source and license in the same change.

## Claims stay modest

The gain over BMI is small, and the essay says so. Keep these limits wherever the result is stated:

- The datasets are small, and the women are all aged 18 to 25. For women, the gain over BMI is too
  small to tell from chance.
- One formula for both sexes is a choice, not a finding that the sexes are alike.
- The index has no categories: we claim no boundaries, neither BMI's nor our own. The page says so
  under the calculator's results and in its last section, which also says that it is not medical
  advice. Both must stay.
- Adjusting BMI for frame size is not new. Cite earlier work, and say when only an abstract was read.

## The page stays self-contained

`docs/index.html` has no dependencies but its icon, no build step and no external requests. It tells visitors that
nothing they type is sent anywhere, so add no analytics, remote fonts or remote scripts.

## Never leak secrets or sensitive information

Assume everything committed may become public, forever, history included. **Never write**, to any
file, commit message, issue, pull request, published page or external service:

- **Secrets:** passwords, tokens, API keys or credentials of any kind, even expired or fake-looking
  ones.
- **Identifying details beyond what the project already names:** IP addresses, MAC addresses,
  e-mail addresses, share names, serial numbers, paths outside the repository, machine names, and
  anything describing the developer's machines.
- **Personal or household information:** schedules, habits, travel, where the developer works or
  lives, and **anyone's real body measurements**. Examples use made-up bodies.

Before writing a file the developer may commit, check it for any of the above; when in doubt, leave
it out and ask. A leak already committed cannot be fixed by a later commit: say so at once, so the
developer can rewrite history and rotate the secret.

**The same holds in conversation:** neither Claude nor the developer mentions any of the above in a
chat. Claude never brings it up, not even to quote what it found; it names the file and line instead.
When the developer's message or pasted output carries some, Claude says so in one line, without
repeating it, so the developer can be more careful next time.

## No autonomous writes allowed

The development of this project assumes that access to Bash, PowerShell, NotebookEdit and Monitor is
fully denied to Claude. As a consequence, Git is also fully denied. Claude edits files only with Edit
and Write, which ask the developer first.

## claude/ organization

The `claude/` directory holds prose, distinct from the `.claude/` harness config. Create it when
first needed, with `TODO.md` plus `active/`, `done/` and `archived/`:

- `active/`: work in progress.
- `done/`: completed, verified work, moved from `active/` as-is, no rename.
- `archived/`: superseded/abandoned/stale docs, moved here as-is with
  a "superseded, see X" note if applicable.

Source code must never reference a `claude/` document (bare filename or
path) -- inline the "why" directly in the code instead.

Within `claude/`, docs may reference each other, but only by bare filename,
because filenames survive moves between the three subdirectories; paths do not.

## Design first, implement later

Do not rush off implementing. First discuss the design thoroughly, then write
the implementation plan as a document in `claude/active/`, and only then apply
it.

## Fenced blocks

When you want the developer to run something themselves, such as shell
commands or a commit, put it inside a fenced block so that they can copy it.
Put each command in its own fenced block: three consecutive commands are
three fenced blocks, never one block holding all three. Commit messages
must be one line only.

The developer works on native Windows, not WSL. The shell is **Git Bash**, never PowerShell or cmd:
every command in a fenced block uses Bash syntax.

## Style: Williams's lessons

All prose, in files and in conversation alike, follows the principles of Joseph M. Williams, *Style:
Lessons in Clarity and Grace*, here in our own words:

- **Characters as subjects, actions as verbs:** "the script fits the exponents", never "the fitting
  of the exponents is done by the script". Avoid nominalizations.
- **Short subjects:** the subject comes first and stays short, with the verb soon after; a long
  clause goes after the verb, never before it.
- **Old before new (cohesion):** begin a sentence with what the reader already knows, end it with
  what is new, so each sentence picks up where the last one left off.
- **Consistent topics (coherence):** the subjects of a paragraph's sentences name the same few
  characters, so the reader sees what the paragraph is about.
- **Stress at the end (emphasis):** put the word that matters most last in its sentence.
- **The point first (motivation):** a paragraph or a section states its problem and its point early,
  then develops them.
- **Concision:** cut what repeats, what the reader can infer, and words that say little (hedges,
  intensifiers, "in order to").
- **Shape long sentences:** when a sentence must be long, keep its core short and add to it at the
  end, rather than packing clauses before the verb.
- **Clarity before elegance:** a sentence is first clear; grace comes from balance and rhythm, never
  at clarity's cost.

## Licensing

The project is released under CC0 1.0 (`LICENSE`): no rights reserved, no credit needed. The datasets
in `data/` are the one exception: they keep their own licenses. Never copy in code or text whose
license demands more than CC0, such as attribution or copyleft.

## No em dashes

Never write em dashes (—) or en dashes (–) to any file in this
repository, Markdown or otherwise. Write a double hyphen (--) instead.
Ordinary hyphens (-) are fine.
