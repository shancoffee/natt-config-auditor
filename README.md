# NATT: Network Audit and Tracking Tool

An automated network configuration auditor built for the DEVASC System Integration project. NATT uses NETCONF to pull the running configuration of a Cisco IOS XE device, compares it against a standardized baseline based on the Cisco IOS XE YANG data model, and alerts Level 1 Support Engineers through the Webex Teams API when discrepancies are found.

## Features

- Retrieves the running configuration over NETCONF (port 830) using a YANG subtree filter
- Compares the configuration against an approved baseline and reports missing or mismatched settings
- Sends drift alerts to a Webex space through the Webex Messages REST API over HTTPS
- Handles unreachable devices without crashing
- Jenkins CI/CD pipeline that lints, tests, and runs the audit, then posts each build result to Webex

## How It Works

1. `netconf_pull.py` connects to the device and retrieves selected parts of the running configuration (Cisco-IOS-XE-native model)
2. `compare.py` flattens the YANG data into `path = value` pairs and checks them against `baseline.json`
3. `auditor.py` prints the configuration and the audit result
4. `webex_alert.py` posts an alert to the L1 Support Webex space if drift is found
5. Jenkins runs the pipeline, and `ci_notify.py` posts the build result to Webex

## Technologies Used

| Requirement | Implementation |
|---|---|
| Programming language | Python 3 |
| Network programmability | NETCONF via `ncclient` |
| Data model | Cisco-IOS-XE-native YANG model |
| REST API over HTTPS | Webex Messages API via `requests` |
| Version control | Git and GitHub (feature branches, pull requests, protected main) |
| CI/CD | Jenkins pipeline running in Docker |
| Testing | `pytest` with mocked external calls, `flake8` linting |
| Test device | Cisco DevNet Catalyst 9300 sandbox (IOS XE) |

## Project Structure

```
natt-config-auditor/
├── auditor.py            # Main script
├── netconf_pull.py       # NETCONF retrieval
├── compare.py            # Flatten and compare logic
├── webex_alert.py        # Webex drift alerts
├── ci_notify.py          # Jenkins build alerts to Webex
├── baseline.json         # Approved configuration standard
├── test_compare.py       # Unit tests for compare and Webex alert
├── test_ci_notify.py     # Unit tests for build alerts
├── Jenkinsfile           # CI/CD pipeline
├── requirements.txt      # Python dependencies
├── setup.cfg             # flake8 settings
└── docs/
    ├── architecture.png  # System architecture diagram
    ├── test-results.md   # Unit test and live test results
    └── scrum-notes.md    # Sprint notes
```

## Setup

1. Connect to the DevNet sandbox VPN (OpenConnect or Cisco Secure Client)
2. Install the dependencies:
```bash
pip3 install -r requirements.txt
```
3. Create an `env.sh` file. This file is ignored by Git and must never be committed:
```bash
export DEVICE_HOST=<device-ip>
export DEVICE_PORT=830
export DEVICE_USER=<username>
export DEVICE_PASS='<password>'
export WEBEX_TOKEN='<bot-token>'
export WEBEX_ROOM_ID='<room-id>'
```
4. Load it:
```bash
source env.sh
```

## Usage

Show the current running configuration:
```bash
python3 auditor.py --dump
```

Run a full audit:
```bash
python3 auditor.py
```

## Testing

```bash
python3 -m pytest -v
python3 -m flake8
```

All Webex calls are mocked, so the tests run offline. See `docs/test-results.md` for the full results.

## Test Scenarios

| Scenario | Expected Result | Status |
|---|---|---|
| Device matches baseline | Reported as compliant, no alert | Passed |
| Configuration is changed | Discrepancy detected, Webex alert sent | Passed |
| Device is unreachable | Error is handled and reported | Passed |

## CI/CD Pipeline

Jenkins polls the repository every 5 minutes and runs:

1. **Install:** creates a virtual environment and installs dependencies
2. **Lint:** runs flake8
3. **Test:** runs the unit tests
4. **Audit:** runs the auditor against the device (marked UNSTABLE if drift is found or the device is unreachable)
5. **Post:** sends the build result to the Webex space

Credentials are stored in Jenkins and never in the code.

## Team Workflow

- `main` is protected: changes go through pull requests, and force pushes and deletions are blocked
- Each change is made on its own branch (for example `feature/unit-tests`, `docs/readme`)
- Tests and lint must pass locally before opening a pull request
- Tasks are tracked on the NATT Sprint board in GitHub Projects

## Team

| Member | Role |
|---|---|
| Lumaad, Cristian Luis M. | Scrum Leader / Lead Developer |
| Zuñiga, Robert John T. | Network Engineer |
| Semacio, Jouie Luis C. | QA / Test Engineer |
| San Jose, Sean Pervin V. | Documentation Specialist |

## Limitations

- The DevNet sandbox reservation is time-limited, so live audits only work while a reservation is active
- Jenkins runs locally on the DEVASC VM and polls GitHub instead of using webhooks
- The baseline currently covers five settings (hostname, domain, password encryption, debug and log timestamps)
- SSH host key checking is disabled for lab use only; production use would need stricter security
