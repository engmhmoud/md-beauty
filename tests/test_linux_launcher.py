import base64
import importlib.machinery
import importlib.util
import json
import os
import zlib

import pytest

LAUNCHER = os.path.join(os.path.dirname(__file__), "..", "linux", "md-beauty-open")
EDGE_LIMIT = 32 * 1024  # what a running Edge reads from a new launch
LINK_FLAG = "--app-launch-url-for-shortcuts-menu-item="


@pytest.fixture
def launched(monkeypatch):
    loader = importlib.machinery.SourceFileLoader("md_beauty_open", LAUNCHER)
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
    monkeypatch.setattr("sys.dont_write_bytecode", True)
    loader.exec_module(module)

    def run(*paths):
        calls = []
        monkeypatch.setattr(module, "launch", lambda *args: calls.append(args))
        module.main([str(p) for p in paths])
        return calls

    return run


def test_small_file_travels_in_the_link(tmp_path, launched):
    page = tmp_path / "ملاحظات 1.md"
    page.write_text("# Hello\n", encoding="utf-8")
    [args] = launched(page.as_uri())
    data = args[-1].removeprefix(LINK_FLAG).split("#open=")[1]
    packed = base64.urlsafe_b64decode(data + "=" * (-len(data) % 4))
    assert json.loads(zlib.decompress(packed, -15)) == [{"name": page.name, "text": "# Hello\n"}]


@pytest.mark.parametrize("size", [15_000, 20_000, 24_000, 40_000, 80_000])
def test_launch_never_passes_edges_limit(tmp_path, launched, size):
    page = tmp_path / "big.md"
    page.write_text(os.urandom(size // 2).hex())  # barely compressible: links from about 11 to 61 KB
    [args] = launched(page)
    longest_folder = 4096
    assert sum(len(a) + 1 for a in args) + longest_folder < EDGE_LIMIT


def test_file_too_big_for_the_link_opens_by_address(tmp_path, launched):
    page = tmp_path / "big.md"
    page.write_text(os.urandom(40_000).hex())
    assert launched(page) == [(f"--app={page.as_uri()}",)]
