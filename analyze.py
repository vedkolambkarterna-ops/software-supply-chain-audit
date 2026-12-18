"""Match package inventories against synthetic exact-version advisories."""
def analyze(data):
    findings = []
    advisories = data["advisories"]
    for advisory in advisories:
        versions = advisory["affected_versions"]
        if not isinstance(versions, list) or any(not isinstance(v, str) for v in versions):
            raise ValueError("affected_versions must be an array of version strings")
    for package in data["packages"]:
        for advisory in advisories:
            if (package["ecosystem"].casefold() == advisory["ecosystem"].casefold()
                and package["name"].casefold() == advisory["name"].casefold()
                and package["version"] in advisory["affected_versions"]):
                severity = float(advisory["severity"])
                if not 0 <= severity <= 10:
                    raise ValueError("Severity must be in [0,10]")
                findings.append({"package":package["name"],"version":package["version"],
                    "advisory":advisory["id"],"severity":severity,"fixed_version":advisory.get("fixed_version")})
    return sorted(findings,key=lambda f:(-f["severity"],f["package"],f["advisory"]))

if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        print(json.dumps(analyze(json.load(handle)), indent=2))
