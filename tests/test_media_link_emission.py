"""CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008: the recorded files read carries the media-library-link key edge."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.exceptions import ParameterError
from scion_sdk.ingest import ContractSource
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.ingest.source_sync import SourceCheckpointState, SourceSyncRunner
from scion_sdk.links import declaration_problem, get_contract, key_node_id, normalize_key

from hdhomerun_mcp.api.api_client_dvr import HDHomeRunApiDvr

pytestmark = pytest.mark.spec("CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008")

CONTRACT_NAME = "media-library-link"
DEVICE_URL = "http://engine.example.invalid"
STORAGE_URL = "http://engine.example.invalid:4999/recorded_files.json"
# 1995-12-15T00:00:00Z
AIRED_1995 = 819_000_000
# a year before 1000: the key year is no four digits
AIRED_BEFORE_1000 = -40_000_000_000


def _client(files: list[dict[str, Any]], discover: dict[str, Any] | None = None) -> Any:
    client = HDHomeRunApiDvr.__new__(HDHomeRunApiDvr)
    client.url = DEVICE_URL
    replies = {
        f"{DEVICE_URL}/discover.json": discover
        if discover is not None
        else {"StorageURL": STORAGE_URL},
        STORAGE_URL: files,
    }
    client._get_json = MagicMock(side_effect=lambda url, **_: replies[url])
    return client


class _Session:
    def __init__(self, files: list[dict[str, Any]]) -> None:
        self._client = _client(files)

    async def call_tool(self, name: str, arguments: Any) -> Any:
        assert name == "hdhomerun_get_recorded_files"
        return self._client.get_recorded_files()

    async def tool_is_read_only(self, name: str) -> bool:
        return True


class _Ingest:
    def __init__(self) -> None:
        self.changes: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.changes.append(changes)
        return SimpleNamespace(batch_digest="d" * 64)


class _Checkpoints:
    async def load(self, connector: str, source_id: str) -> Any:
        return SourceCheckpointState(connector=connector, source_id=source_id), 0

    async def store(self, state: Any, version: int) -> int:
        return version + 1


def _file(
    program_id: str, title: str, airdate: Any, category: str = "movies"
) -> dict[str, Any]:
    record: dict[str, Any] = {
        "ProgramID": program_id,
        "Title": title,
        "Category": category,
    }
    if airdate is not None:
        record["OriginalAirdate"] = airdate
    return record


def _spec() -> Any:
    declaration = load_declaration("hdhomerun_mcp")
    return next(s for s in declaration.sources if s.source_id == "hdhomerun-recordings")


def _sync(files: list[dict[str, Any]]) -> tuple[Any, Any]:
    ingest = _Ingest()
    runner = SourceSyncRunner(
        connector="hdhomerun-mcp",
        server="hdhomerun-mcp",
        session=_Session(files),
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=ContractSource(digest="0" * 64),
    )
    report = asyncio.run(runner.sync(_spec(), mode="full"))
    return report, ingest


def test_the_declared_edge_names_the_contract_and_the_peer_role() -> None:
    spec = _spec()
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )
    assert declaration_problem(CONTRACT_NAME, "peer", spec.record_type) is None


def test_a_recorded_movie_carries_the_key_the_contract_mints() -> None:
    report, ingest = _sync([_file("p1", "Heat", AIRED_1995)])
    contract = get_contract(CONTRACT_NAME)
    key = normalize_key(contract, "movie|Heat|1995")
    node = key_node_id(contract, key)
    (changes,) = ingest.changes
    assert [(r.source.id, r.target, r.relationship) for r in changes.relationships] == [
        ("p1", node, "hasLinkKey")
    ]
    key_nodes = {e.id: e for e in changes.entities if e.node_type == "LinkKey"}
    assert key_nodes[node].properties == {"contract": CONTRACT_NAME, "key": key}
    assert report.link_refusals == 0


def test_title_case_and_punctuation_reach_the_same_key_node() -> None:
    _, ingest = _sync(
        [_file("p1", "Heat", AIRED_1995), _file("p2", "  HEAT! ", AIRED_1995)]
    )
    (changes,) = ingest.changes
    assert len({r.target for r in changes.relationships}) == 1
    assert len(changes.relationships) == 2


def test_an_episode_or_an_undated_movie_takes_no_key() -> None:
    report, ingest = _sync(
        [
            _file("p1", "Nightly News", AIRED_1995, category="news"),
            _file("p2", "Ronin", None),
        ]
    )
    (changes,) = ingest.changes
    assert changes.relationships == ()
    assert report.link_refusals == 0
    assert report.submitted == 2


def test_an_unusable_key_is_refused_for_that_edge_only() -> None:
    report, ingest = _sync(
        [_file("p1", "Heat", AIRED_1995), _file("p2", "Heat", AIRED_BEFORE_1000)]
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    assert [s.record_id for s in report.link_refusal_samples] == ["p2"]
    assert report.link_refusal_samples[0].code == "LINK_KEY_INVALID"
    (changes,) = ingest.changes
    assert {r.source.id for r in changes.relationships} == {"p1"}
    assert {e.id for e in changes.entities if e.node_type == "Recording"} == {"p1", "p2"}


def test_a_device_with_no_record_engine_refuses_the_default_read() -> None:
    client = _client([], discover={"FriendlyName": "tuner"})
    with pytest.raises(ParameterError):
        client.get_recorded_files()


def test_the_served_resource_carries_the_contract_edge() -> None:
    import json

    from fastmcp import Client
    from scion_sdk.connector import build_server

    _, mcp = build_server("hdhomerun_mcp", command_args=[])

    async def read() -> Any:
        async with Client(mcp) as client:
            return json.loads((await client.read_resource("connector://resources"))[0].text)

    served = asyncio.run(read())
    source = next(s for s in served["sources"] if s["source_id"] == "hdhomerun-recordings")
    (edge,) = source["edges"]
    assert (edge["contract"], edge["role"], edge["relationship"]) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )
