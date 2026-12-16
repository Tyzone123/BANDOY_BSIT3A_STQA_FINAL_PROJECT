# Screenshots

Pytest captures a screenshot after each passed or failed test call. Successful screenshots go in `success/`; failed screenshots go in `failed/`. Names include the sanitized test ID, xdist worker, and UUID so parallel runs do not overwrite files. A failed test may have more than one image if a retry also fails.

Interpret images with the matching JUnit and HTML reports. The special-account image issue is tracked in `BUG_REPORTS/Issue Log.md`.
