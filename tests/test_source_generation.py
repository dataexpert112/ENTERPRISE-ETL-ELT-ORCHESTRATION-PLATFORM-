from pathlib import Path

from ingestion.generate_sources import generate_sources


def test_source_generation_writes_expected_formats(tmp_path, monkeypatch):
    import ingestion.generate_sources as generator
    monkeypatch.setattr(generator, "OUTPUT", tmp_path)
    counts = generator.generate_sources(rows=100)
    assert set(counts) == {"customers", "orders", "products", "payments", "inventory", "api_data"}
    assert counts["customers"] == 103
    assert counts["orders"] == 202
    assert (tmp_path / "customers.csv").exists()
    assert (tmp_path / "customers.json").exists()
    assert (tmp_path / "customers.parquet").exists()
