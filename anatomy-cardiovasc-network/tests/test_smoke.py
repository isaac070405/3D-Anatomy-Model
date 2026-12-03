from pathlib import Path

import pytest

import anatomy_cardiovasc_network as pkg
from anatomy_cardiovasc_network.figures import REGISTRY
from anatomy_cardiovasc_network.flow import CO, compute


def test_graph_loads_and_is_tagged():
    d = pkg.load()
    assert len(d["edges"]) > 300
    assert {e["evidence"] for e in d["edges"]} == {"sourced", "estimate"}


def test_flow_covers_every_edge():
    d = compute()
    assert all(e["flow_mL_s"] is not None for e in d["edges"])
    root = next(e for e in d["edges"] if e["id"] == "PUL01")
    assert root["flow_mL_s"] == pytest.approx(CO)


@pytest.mark.parametrize("n", sorted(REGISTRY))
def test_each_figure_writes_files(n, tmp_path):
    written = REGISTRY[n].run(tmp_path, png=False)
    assert written and all(Path(p).stat().st_size > 1000 for p in written)
