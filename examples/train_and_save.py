"""Train, save and reload a small dialect classifier."""
import os
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from shamy_arabic import DialectClassifier  # noqa: E402

training = {
    "EGY": ["ازيك يا باشا", "انا رايح الشغل", "عامل ايه النهاردة"],
    "GLF": ["شلونك يا طويل العمر", "وين رايح الحين", "عساك بخير"],
}
sample = "ازيك يا باشا"
model = DialectClassifier().fit(training)

with tempfile.TemporaryDirectory() as directory:
    path = os.path.join(directory, "dialect.json")
    model.save(path)
    loaded = DialectClassifier.load(path)
    for classifier in (model, loaded):
        print(classifier.predict(sample), classifier.predict_proba(sample))
    assert loaded.predict(sample) == model.predict(sample)
    assert loaded.predict_proba(sample) == model.predict_proba(sample)

print("The loaded model gives the same answer.")
