from app.core.rate_limit_monitor import rate_limit_monitor


def test_rate_limited_model_is_unavailable(monkeypatch):
    monkeypatch.setattr(rate_limit_monitor, "models", {})
    model = "test-model"

    assert rate_limit_monitor.check_can_use_model(model)
    rate_limit_monitor.mark_rate_limited(model, reset_time_seconds=60)
    assert not rate_limit_monitor.check_can_use_model(model)
