import unittest
from analyze import analyze
class Tests(unittest.TestCase):
    def test_no_substring_version_matching(self):
        package = dict(ecosystem="demo", name="example", version="1")
        advisory = dict(package, id="A", severity=5, affected_versions="10")
        data = {"packages": [package], "advisories": [advisory]}
        with self.assertRaisesRegex(ValueError, "affected_versions"):
            analyze(data)
        advisory["affected_versions"] = ["10"]
        self.assertEqual(analyze(data), [])

    def test_match(self):
        data = {"packages":[dict(ecosystem="pypi",name="demo",version="1")],
                "advisories":[dict(id="demo-1",ecosystem="PyPI",name="Demo",affected_versions=["1"],severity=8)]}
        self.assertEqual(len(analyze(data)),1)
        data["packages"][0]["version"]="2"
        self.assertEqual(analyze(data),[])
    def test_empty(self):
        self.assertEqual(analyze({"packages":[],"advisories":[]}),[])
