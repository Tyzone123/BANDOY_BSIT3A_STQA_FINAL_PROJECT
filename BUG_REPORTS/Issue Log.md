# Issue Log

| ID | Classification | Module/account | Summary | Evidence | Status |
|---|---|---|---|---|---|
| SCRIPT-001 | Automation script issue | Cart, checkout, inventory, overview, logout | Initial execution had 26 failures caused by premature state reads and an invalid Select wait call. Page-object waits and sort handling were corrected; final run passed 58/58. This was not an application defect. | SCREENSHOTS/failures/ contains the initial-run screenshots; latest report is TEST_REPORTS/test_report.html. | Closed |
| ACCT-001 | Expected account behavior observed | Login | locked_out_user was rejected; problem_user, performance_glitch_user, error_user, and visual_user reached inventory. Their downstream UI quirks were not tested in this suite. | JUnit cases TC-LOGIN-007 to TC-LOGIN-011. | Recorded |
| APP-001 | Application defect | All tested modules | No application defect was verified in the final execution. | Final JUnit report: 58 passed, 0 failed. | Not filed |