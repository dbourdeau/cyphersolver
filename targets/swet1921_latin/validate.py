"""Run the repository validator on the entire Latin body, with the two period corpora."""
import json
import string
import sys

from period import model
from replay import ROOT

sys.path.insert(0, str(ROOT.parents[1] / "docs"))
import _validate as validator


class Period(validator.Scorer):
    def __init__(self, model_id, norm=None):
        assert model_id == "swet-de-fr"
        self.model_id = model_id
        self.m = validator.lm.DenseLM(model("de-trim", "fr-trim"), 4, string.ascii_lowercase)

    def enc(self, value):
        return self.m.encode(value)


if __name__ == "__main__":
    validator.Scorer = Period
    result = validator.validate(ROOT.name, seed=1, control="--control" in sys.argv)
    print(json.dumps(result, indent=2))
    if "--control" not in sys.argv and result.get("verdict") != "pass":
        sys.exit(1)
