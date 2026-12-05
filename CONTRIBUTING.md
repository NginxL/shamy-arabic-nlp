# Contributing to shamy-arabic-nlp

Thanks for looking. This is a small library with a narrow promise: Arabic text
normalization, Arabizi to Arabic conversion, and a dialect classifier baseline, in pure
Python, with no dependencies and no model downloads.

## The rules that matter

1. **No dependencies and no downloaded models.** The package must stay installable with
   `pip install shamy-arabic-nlp` and nothing else. Test-only tools are fine: add them to
   the `dev` group in `[dependency-groups]` and commit the updated `uv.lock` (`uv lock`)
   with the change.
2. **Python 3.8 or newer.** CI runs the suite on 3.8 through 3.13.
3. **Tests come with the change.** Every new function or behaviour change needs a test in
   `tests/test_arabic.py`.
4. **Lexicon entries have to be real.** If you add a word to `LEXICON` in
   `shamy_arabic/arabizi.py`, say where the spelling comes from: a dialect dictionary, a
   published paper, or your own native usage with two example sentences. A wrong entry is
   worse than a missing one, because it silently corrupts text. Please do not paste
   machine-generated word lists.
5. **Do not pad the corpus or the numbers.** The dialect model is a baseline trained on a
   small original corpus. Growing that corpus by copying the held-out sentences, or by
   generating sentences with a model, inflates the accuracy figure without making the
   model better. Improvements to the code are welcome; improvements to the scoreboard
   are not.

## Setting up

The project is managed with [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/omarelshamy25x/shamy-arabic-nlp.git
cd shamy-arabic-nlp
uv sync
uv run pytest -q
```

`uv sync` creates `.venv`, installs the package in editable mode and adds the test
dependency at the version pinned in `uv.lock`.

## Where help is most useful

- **Lexicon coverage.** Egyptian, Levantine, Gulf and Maghrebi Arabizi words that the
  letter rules currently get wrong. The `2` for qaf case and word-final `-a` as ta marbuta
  are the two places it fails most often.
- **Edge-case tests.** Mixed Arabic and Latin text, digits inside words, punctuation,
  empty strings, very long tokens.
- **Documentation.** A clear table of the digit conventions (2, 3, 5, 6, 7, 8, 9) and the
  ambiguities that cannot be resolved without context.
- **Classifier diagnostics.** A per-class accuracy or confusion-matrix helper, as an
  addition, not a rewrite of the model.

## What we will not take

- New dependencies, downloaded model files, or training data of unclear licence.
- Word lists with no source.
- Changes that only improve a reported metric.

## Claiming an issue

Say so on the issue and wait for a reply before you start. One account can hold up to
three claimed issues at a time: claim more and the first three stand, while the rest stay
open for other people until those are done.

## Pull requests

Keep them small and focused on one thing. Say what changed and why, link the issue it
closes, and add a line to `CHANGELOG.md` under an `Unreleased` heading. CI has to be green
on all six Python versions before merge.

## Licence

Contributions are accepted under the MIT licence that covers this project.
