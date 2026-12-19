import pytest

from conftest import usage
import common


def test_plain_cost():
    # 1M input at $4 + 1M output at $20 on claude-opus-5-5
    assert common.cost_usd(usage(1_000_000, 1_000_000), "claude-opus-5-5") == pytest.approx(24.00)


def test_cache_tokens_are_counted():
    u = usage(input_tokens=0, output_tokens=0, cache_write=1_000_000, cache_read=1_000_000)
    # write: 4.00 * 1.25 = 5.00, read: 0.20
    assert common.cost_usd(u, "claude-opus-5-5") == pytest.approx(5.20)


def test_cached_call_is_cheaper_than_uncached():
    cached = usage(input_tokens=50, output_tokens=200, cache_read=2000)
    uncached = usage(input_tokens=2050, output_tokens=200)
    assert common.cost_usd(cached, "claude-opus-5-5") < common.cost_usd(uncached, "claude-opus-5-5")


def test_usage_without_cache_fields_still_works():
    from types import SimpleNamespace

    u = SimpleNamespace(input_tokens=1000, output_tokens=1000)
    assert common.cost_usd(u, "claude-haiku-5-5") == pytest.approx((1000 * 0.10 + 1000 * 0.50) / 1e6)


def test_none_cache_fields_count_as_zero():
    u = usage(1000, 1000, cache_write=None, cache_read=None)
    assert common.cost_usd(u, "claude-sonnet-5-5") == pytest.approx((1000 * 2 + 1000 * 10) / 1e6)


def test_batch_is_half_price():
    u = usage(1000, 1000)
    assert common.cost_usd(u, "claude-opus-5-5", batch=True) == pytest.approx(common.cost_usd(u, "claude-opus-5-5") / 2)


def test_unknown_model_raises_instead_of_zero():
    with pytest.raises(common.UnknownModelPrice):
        common.cost_usd(usage(), "some-model-nobody-priced")


def test_price_override_for_the_configured_model(monkeypatch):
    monkeypatch.setattr(common, "MODEL", "my-new-model")
    monkeypatch.setenv("PRICE_PER_MTOK", "3,15")
    assert common.price_for("my-new-model") == (3.0, 15.0, pytest.approx(0.3))
    assert common.cost_usd(usage(1_000_000, 0), "my-new-model") == pytest.approx(3.0)


def test_bad_override_is_rejected(monkeypatch):
    monkeypatch.setattr(common, "MODEL", "my-new-model")
    monkeypatch.setenv("PRICE_PER_MTOK", "3")
    with pytest.raises(common.UnknownModelPrice):
        common.price_for("my-new-model")
