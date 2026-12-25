from ci_notify import build_message


def test_success_message():
    msg = build_message("SUCCESS", "natt", "5", "abc1234", "http://x")
    assert "SUCCESS" in msg and "natt #5" in msg


def test_failure_icon():
    msg = build_message("FAILURE", "natt", "6", "abc1234", "http://x")
    assert msg.startswith("❌")
