from lab.canary import StickyRouter


def test_ramp_keeps_stable_session_when_bucket_enters_canary():
    router = StickyRouter()
    stable_session = next(f"ticket-{i}" for i in range(100) if 5 <= router.bucket(f"ticket-{i}") < 25)
    new_session = next(f"new-{i}" for i in range(100) if 5 <= router.bucket(f"new-{i}") < 25)

    router.set_percent(5)
    assert router.assign(stable_session) == "stable"
    for percent in (25, 50):
        router.set_percent(percent)
        assert router.assign(stable_session) == "stable"
        assert router.assign(new_session) == "canary"


def test_abort_drains_open_canary_sessions_and_sends_new_sessions_to_stable():
    router = StickyRouter()
    router.set_percent(100)
    for session in ("ticket-z", "ticket-closed", "ticket-a"):
        assert router.assign(session) == "canary"
    router.end_session("ticket-closed")

    assert router.abort() == ["ticket-a", "ticket-z"]
    assert router.canary_percent == 0
    assert router.assign("ticket-z") == "canary"
    assert router.assign("ticket-closed") == "stable"
    router.set_percent(50)
    assert router.assign("ticket-new") == "stable"
