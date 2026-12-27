"""End-to-end test: run `dbt build` and check the built marts in DuckDB."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import duckdb
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _dbt_executable() -> str:
    candidate = Path(sys.executable).parent / "dbt"
    if candidate.exists():
        return str(candidate)
    found = shutil.which("dbt")
    if not found:
        pytest.skip("dbt executable not installed")
    return found


@pytest.fixture(scope="module")
def built_db():
    """Run dbt build (seeds, models and data tests) into the project target."""
    proc = subprocess.run(
        [
            _dbt_executable(),
            "build",
            "--profiles-dir",
            str(ROOT),
            "--project-dir",
            str(ROOT),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, (proc.stdout + proc.stderr)[-3000:]
    db_path = ROOT / "target" / "crypto_analytics.duckdb"
    assert db_path.exists()
    return db_path


def test_dbt_build_creates_expected_rows(built_db):
    con = duckdb.connect(str(built_db), read_only=True)
    try:
        assert con.execute("select count(*) from main.stg_transactions").fetchone()[0] == 7
        assert con.execute("select count(*) from main.fact_daily_tx_volume").fetchone()[0] == 4
        assert con.execute("select count(*) from main.dim_addresses").fetchone()[0] == 5
    finally:
        con.close()


def test_daily_volume_mart_values(built_db):
    con = duckdb.connect(str(built_db), read_only=True)
    try:
        rows = con.execute(
            "select cast(transaction_date as varchar), asset, tx_count, "
            "total_volume_usd from main.fact_daily_tx_volume "
            "order by transaction_date, asset"
        ).fetchall()
    finally:
        con.close()
    assert rows == [
        ("2026-02-01", "USDC", 2, 17000.0),
        ("2026-02-01", "WETH", 2, 6000.0),
        ("2026-02-02", "USDC", 1, 2500.0),
        ("2026-02-02", "WETH", 2, 4125.0),
    ]


def test_dbt_run_artifacts_exist(built_db):
    assert (ROOT / "target" / "manifest.json").exists()
    assert (ROOT / "target" / "run_results.json").exists()
