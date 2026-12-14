# Test Plan

## Objectives
Check shopping functionality, negative authentication and checkout validation, calculations, regression behavior, and logout access control.

## Scope and resources
Chrome, Python, Selenium, Pytest, and SauceDemo. Source is in SOURCE_CODE/; reports and evidence are saved in their deliverable folders.

## Approach
Use a function-scoped Chrome fixture, POM classes, explicit waits, unique case IDs, parametrization, and assertions. Run serially for baseline; xdist is optional after confirming browser capacity.

## Entry and exit
Entry: dependencies installed, Chrome available, target reachable. Exit: every catalog case has an outcome; each failure is investigated and classified; report and summary reflect actual execution.

## Risks
Network/driver availability and intentionally unusual special-account behavior can affect results. A failed script assertion is not automatically an application defect.