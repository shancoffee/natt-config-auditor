import json
import os
import sys
from netconf_pull import get_running_config
from compare import flatten, compare


def main():
    host = os.environ["DEVICE_HOST"]
    try:
        running = flatten(get_running_config())
    except Exception as e:
        print(f"ERROR: Could not reach {host} via NETCONF: {e}")
        return 2

    print(f"Running-config of {host}:")
    for path, val in running.items():
        print(f"  {path} = {val}")

    if "--dump" in sys.argv:
        return 0

    with open("baseline.json") as f:
        baseline = json.load(f)

    issues = compare(running, baseline)
    if not issues:
        print("\nDevice is COMPLIANT")
        return 0

    print(f"\n{len(issues)} discrepancy(s) found:")
    for i in issues:
        print(f"  [{i['type']}] {i['path']}: "
              f"expected {i['expected']}, got {i['actual']}")

    if os.environ.get("WEBEX_TOKEN"):
        from webex_alert import send_alert
        send_alert(host, issues)
        print("Webex alert sent.")
    else:
        print("WEBEX_TOKEN not set, skipping Webex alert.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
