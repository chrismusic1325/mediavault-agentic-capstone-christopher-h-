# Tool-Evolution Drill

## Change attempted
Narrow the retrieval keyword fallback so ordinary uppercase terms no longer force literal retrieval.

## What broke
Before the fix, Q2 and Q5 reached the expected content through the wrong retrieval method. The ground-truth suite scored 4/6 (67%).

## What the harness detected
The fixed expected-document/method checks identified the regression. The suite failed the 80% floor.

## Fix
Keyword fallback was limited to code-like identifiers containing an underscore or digit.

## Final result
6/6 (100%), with previously passing cases still passing and confidential content still excluded for internal roles.

## Self-improving loop
Run -> observe 67% -> diagnose fallback scope -> change tool logic -> rerun -> 100% -> regression check.
