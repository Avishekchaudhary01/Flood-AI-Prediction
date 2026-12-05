def test_demo_dataset_exists():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    assert (root / "dataset" / "raw" / "demo_flood_data.csv").exists()
