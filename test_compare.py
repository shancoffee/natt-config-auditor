import os
from unittest.mock import patch, MagicMock
from compare import flatten, compare
from webex_alert import send_alert


def test_flatten_skips_xmlns():
    data = {"@xmlns": "http://cisco.com", "hostname": "cat9300"}
    assert flatten(data) == {"hostname": "cat9300"}


def test_flatten_nested_paths():
    data = {"service": {"password-encryption": None}}
    assert flatten(data) == {"service/password-encryption": None}


def test_compliant():
    running = {"hostname": "cat9300"}
    assert compare(running, {"hostname": "cat9300"}) == []


def test_mismatch():
    issues = compare({"hostname": "cat9300-DRIFT"}, {"hostname": "cat9300"})
    assert issues[0]["type"] == "MISMATCH"
    assert issues[0]["actual"] == "cat9300-DRIFT"


def test_missing():
    issues = compare({}, {"service/password-encryption": None})
    assert issues[0]["type"] == "MISSING"


@patch.dict(os.environ, {"WEBEX_TOKEN": "fake", "WEBEX_ROOM_ID": "room1"})
@patch("webex_alert.requests.post")
def test_webex_alert_sends_message(mock_post):
    mock_post.return_value = MagicMock(status_code=200)
    issues = [{"path": "hostname", "type": "MISMATCH",
               "expected": "cat9300", "actual": "cat9300-DRIFT"}]
    send_alert("10.10.20.181", issues)
    sent = mock_post.call_args.kwargs["json"]
    assert sent["roomId"] == "room1"
    assert "CONFIG DRIFT" in sent["markdown"]
