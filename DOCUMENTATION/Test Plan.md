# Test Plan

## Objectives
Check shopping functionality, negative authentication and checkout validation, calculations, regression behavior, and logout access control.

## Scope and resources
Chrome, Python, Selenium, Pytest, and SauceDemo. Source is in SOURCE_CODE/; reports and evidence are saved in their deliverable folders.

## Approach
Use a function-scoped Chrome fixture, POM classes, explicit waits, unique case IDs, parametrization, and assertions. Run serially for baseline; xdist is optional after confirming browser capacity. Pytest retries a failed test once to absorb transient navigation timeouts; persistent failures remain in the final reports.

## Schedule

| Phase | Planned activities | Completion evidence |
|---|---|---|
| Planning | Confirm scope, accounts, risks, and test cases. | Approved test plan and catalog. |
| Implementation | Build page objects, fixtures, and automated tests. | Source code and collected case IDs. |
| Execution | Run the suite, review failures, and retest fixes. | JUnit XML, HTML report, and screenshots. |
| Reporting | Update the catalog, issue log, summary, and defense materials. | Completed deliverable folder. |

## Entry and exit
Entry: dependencies installed, Chrome available, target reachable. Exit: every catalog case has an outcome; each failure is investigated and classified; report and summary reflect actual execution.

## Risks
Network/driver availability and intentionally unusual special-account behavior can affect results. A failed script assertion is not automatically an application defect. Current known behavior: `problem_user` maps all six product cards to one image asset; TC-PROD-015 checks and records it.