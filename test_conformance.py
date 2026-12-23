# SPDX-License-Identifier: Apache-2.0
import json
import unittest
try:
    from .validate import BASE, validate
except ImportError:
    from validate import BASE, validate


class Exchange(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((BASE / "examples/astronomy.json").read_text())

    def test_examples(self):
        validate(self.data)
        self.data["classes"] = [{"id":"x-camera","name":"Camera","parent":"host"}]
        self.data["items"][0]["class"] = "x-camera"
        validate(self.data)

    def test_invalid(self):
        for change in (
            lambda x: x.update(version="next"),
            lambda x: x["items"].append(x["items"][0]),
            lambda x: x["locations"][0].update(parent="dome"),
            lambda x: x["items"][1].update(location="lost"),
            lambda x: x["items"][0]["attributes"].update(port=True),
            lambda x: x["relationships"][0].update(to="missing"),
            lambda x: x["relationships"].append(x["relationships"][0]),
            lambda x: x["items"][0].update(purpose=" "),
            lambda x: x["items"][0].update(extra="rejected"),
        ):
            data = json.loads(json.dumps(self.data))
            change(data)
            with self.assertRaises(ValueError):
                validate(data)
