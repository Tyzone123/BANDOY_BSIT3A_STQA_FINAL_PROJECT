# Issue Log

| ID | Classification | Module/account | Summary | Evidence | Status |
|---|---|---|---|---|---|
| SCRIPT-001 | Automation/environment flake | Cart, checkout, inventory, overview, logout | A first full run had 25 navigation timeouts. All 25 passed when rerun once. The suite now retries a failed test once; a persistent failure remains reported. | JUnit and HTML reports for the latest run. | Mitigated; monitor |
| ACCT-001 | Expected account behavior observed | Login | `locked_out_user` is rejected; `problem_user`, `performance_glitch_user`, `error_user`, and `visual_user` can reach inventory. | Login cases TC-LOGIN-007 to TC-LOGIN-011. | Recorded |
| APP-001 | Reproducible account-specific application behavior | Inventory / `problem_user` | All six product cards use the same `sl-404` image source instead of product-specific images. `TC-PROD-015` verifies distinct image sources and remains failed while this behavior persists. | `TC-PROD-015`, its failed screenshot, and the latest JUnit report. | Open; account-specific |
