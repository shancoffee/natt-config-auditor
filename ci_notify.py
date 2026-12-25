import os
import sys
import requests

WEBEX_URL = "https://webexapis.com/v1/messages"


def build_message(result, job, number, commit, url):
    icon = {"SUCCESS": "✅", "UNSTABLE": "⚠️"}.get(result, "❌")
    return (f"{icon} **Jenkins build {result}**\n"
            f"- Job: {job} #{number}\n"
            f"- Commit: {commit}\n"
            f"- Link: {url}")


def main():
    result = sys.argv[1] if len(sys.argv) > 1 else "UNKNOWN"
    msg = build_message(
        result,
        os.environ.get("JOB_NAME", "local"),
        os.environ.get("BUILD_NUMBER", "0"),
        os.environ.get("GIT_COMMIT", "")[:7],
        os.environ.get("BUILD_URL", "n/a"),
    )
    r = requests.post(
        WEBEX_URL,
        headers={"Authorization": f"Bearer {os.environ['WEBEX_TOKEN']}"},
        json={"roomId": os.environ["WEBEX_ROOM_ID"], "markdown": msg},
        timeout=10,
    )
    r.raise_for_status()
    print("Build result sent to Webex")


if __name__ == "__main__":
    main()
