# Issue Log

| ID | Classification | Module/account | Summary | Evidence | Status |
|---|---|---|---|---|---|
| SCRIPT-001 | Automation script issue | Cart, checkout, inventory, overview, logout | An earlier run reported 26 test failures caused by premature state reads and an invalid Select wait call. Page-object waits and sort handling were corrected; the saved final run passed 58/58. This was not an application defect. Earlier screenshots were removed as historical evidence. | TEST_REPORTS/test_report.html and TEST_REPORTS/junit.xml (run dated 14-Dec-2026). | Closed |
| ACCT-001 | Expected account behavior observed | Login | locked_out_user was rejected; problem_user, performance_glitch_user, error_user, and visual_user reached inventory. Their downstream UI quirks were not tested in this suite. | JUnit cases TC-LOGIN-007 to TC-LOGIN-011. | Recorded |
| APP-001 | Execution observation; no defect verified | All tested modules | No application defect was verified in the saved final execution. | JUnit report: 58 passed, 0 failed. | Recorded |
