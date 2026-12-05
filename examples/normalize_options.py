"""Show the effect of every normalize() option on one string."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from shamy_arabic import normalize  # noqa: E402

text = "أَهْلاً بِكُم ١٢٣ جداااا؟ مدرسة على"
settings = [
    ("default", {}),
    ("alef=False", {"alef": False}),
    ("ya=True", {"ya": True}),
    ("ta_marbuta=True", {"ta_marbuta": True}),
    ("digits=False", {"digits": False}),
    ("punct=False", {"punct": False}),
    ("repeats=0", {"repeats": 0}),
    ("diacritics=False", {"diacritics": False}),
]

for label, options in settings:
    print(f"{label}: {normalize(text, **options)}")
