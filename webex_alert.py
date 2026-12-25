import os
import requests

WEBEX_URL = "https://webexapis.com/v1/messages"


def send_alert(device, issues):
    lines = [f"**[CONFIG DRIFT] {device}**",
             f"{len(issues)} discrepancy(s) found:", ""]
    for i in issues:
        lines.append(f"- `{i['path']}` ({i['type']}): "
                     f"expected **{i['expected']}**, got **{i['actual']}**")

    r = requests.post(
        WEBEX_URL,
        headers={"Authorization": f"Bearer {os.environ['WEBEX_TOKEN']}"},
        json={"roomId": os.environ["WEBEX_ROOM_ID"],
              "markdown": "\n".join(lines)},
        timeout=10,
    )
    r.raise_for_status()
