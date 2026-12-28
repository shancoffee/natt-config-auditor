# Test Results

## Unit Tests

Run with:
```
pip3 install -r requirements.txt
python3 -m pytest -v
python3 -m flake8
```

| Test File | Test | Result |
|---|---|---|
| test_compare.py | test_flatten_skips_xmlns | Passed |
| test_compare.py | test_flatten_nested_paths | Passed |
| test_compare.py | test_compliant | Passed |
| test_compare.py | test_mismatch | Passed |
| test_compare.py | test_missing | Passed |
| test_compare.py | test_webex_alert_sends_message | Passed |
| test_ci_notify.py | test_success_message | Passed |
| test_ci_notify.py | test_failure_icon | Passed |

**Total:** 8 passed. flake8 reported no issues.

## Live Test Scenarios (Cisco DevNet Catalyst 9300 sandbox)

| # | Scenario | Steps | Expected Result | Actual Result |
|---|---|---|---|---|
| 1 | Device matches baseline | Run `python3 auditor.py` | COMPLIANT, no alert | Passed |
| 2 | Configuration drift | Change hostname to `cat9300-DRIFT` via SSH, run the audit | MISMATCH detected, Webex alert sent | Passed |
| 3 | Device unreachable | Disconnect the VPN, run the audit | Error handled and reported | Passed |

## Jenkins Builds

| Build | Result | Notes |
|---|---|---|
| #1 | UNSTABLE | VPN disconnected, Audit stage could not reach the switch |
| #2 | FAILURE | Jenkins container could not resolve github.com while the VPN was on |
| #3 | SUCCESS | All stages passed after fixing the container DNS |
| #4 | SUCCESS | All stages passed |
