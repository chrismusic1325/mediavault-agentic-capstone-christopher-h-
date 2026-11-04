# Reflection 001 - Retrieval calibration

Before: 4/6 ground-truth checks passed (67%).
Observed failure: keyword fallback treated ordinary uppercase terms such as JSON and HTTP as code-like literals.
Change: narrowed literal fallback to code-like identifiers containing an underscore or digit.
After: 6/6 checks passed (100%).
Regression: previously passing cases remained passing.
