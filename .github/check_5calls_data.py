"""Checks the 5 Calls API needs that upstream's validator doesn't make.

Every current legislator must have a Bioguide ID, which the API uses as the
rep's ID, and a DC phone number. Run from the root of the repo.
"""

import collections
import re
import sys

import yaml

with open("legislators-current.yaml") as f:
    legislators = yaml.load(f, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))

errors = []
for legislator in legislators:
    term = legislator["terms"][-1]
    name = "%s (%s %s)" % (legislator["name"]["last"], term["state"], term["type"])
    if not legislator["id"].get("bioguide"):
        errors.append(name + " has no Bioguide ID")
    if not re.fullmatch(r"\d{3}-\d{3}-\d{4}", str(term.get("phone") or "")):
        errors.append("%s has no valid DC phone: %r" % (name, term.get("phone")))

ids = collections.Counter(l["id"].get("bioguide") for l in legislators)
errors += ["Bioguide ID %s is used %d times" % (i, n) for i, n in ids.items() if i and n > 1]

for error in errors:
    print(error)
print("%d legislators, %d problems" % (len(legislators), len(errors)))
sys.exit(1 if errors else 0)
