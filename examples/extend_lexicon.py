"""Extend the Arabizi lexicon for the lifetime of this process."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from shamy_arabic import arabizi_to_arabic  # noqa: E402
from shamy_arabic.arabizi import LEXICON  # noqa: E402

word = "koshary"
print("before:", arabizi_to_arabic(word))

# This in-memory change lasts only for the running Python process.
LEXICON[word] = "كشري"
print("after:", arabizi_to_arabic(word))
