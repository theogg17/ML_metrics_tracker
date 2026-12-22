from ml_metrics_tracker.metrics import interval_sales
from ml_metrics_tracker.store import normalize, connect, save_run


def test_no_claim_without_verification():
    before = {"item_id": "MLU123", "sold_quantity": 10, "collected_at": "2026-01-01T00:00:00+00:00"}
    after = {"item_id": "MLU123", "sold_quantity": 14, "collected_at": "2026-01-02T00:00:00+00:00"}
    assert interval_sales(before, after).units is None
    x = interval_sales(before, after, verified_counter=True)
    assert x.units == 4 and x.days == 1


def test_counter_reset_not_negative_sales():
    a = {"item_id": "MLU123", "sold_quantity": 20, "collected_at": "2026-01-01T00:00:00+00:00"}
    b = {"item_id": "MLU123", "sold_quantity": 1, "collected_at": "2026-01-02T00:00:00+00:00"}
    assert interval_sales(a, b, verified_counter=True).units is None


def test_missing_and_bucketed_counters_are_not_exact():
    assert normalize({"id": "MLU123", "sold_quantity": "100+"})["sold_quantity"] is None
    assert normalize({"id": "MLU123"})["sold_quantity_quality"] == "unavailable"


def test_persistence(tmp_path):
    conn = connect(str(tmp_path / "observations.sqlite3"))
    save_run(conn, "run-1", "2026-01-01T00:00:00+00:00", "vacuum bags",
             [{"id": "MLU123", "price": 690, "currency_id": "UYU", "sold_quantity": 42}])
    assert conn.execute("SELECT COUNT(*) FROM observations").fetchone()[0] == 1
    assert conn.execute("SELECT sold_quantity_quality FROM observations").fetchone()[0] == "numeric_unverified"
    conn.close()
