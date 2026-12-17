# HDHomeRun

[Pages](https://knuckles-team.github.io/hdhomerun-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=hdhomerun-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/hdhomerun-mcp)](https://pypi.org/project/hdhomerun-mcp/) [![License](https://img.shields.io/pypi/l/hdhomerun-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/hdhomerun-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/hdhomerun-mcp/actions/workflows/connector.yml)

Check and control an HDHomeRun TV tuner on your network: find it, read its channel lineup and signal, scan for channels, and manage cloud DVR recordings.

## What you can ask

- Which HDHomeRun devices are on my network, and what firmware is each running?
- What is the signal strength and quality on channels 5.1 and 7.1?
- Record every new episode of this series and show me which recordings I already have.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="HDHomeRun tools")`. Arbora serves this connector as the fleet server `hdhomerun-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `hdhomerun-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install hdhomerun-mcp
HDHOMERUN_URL=http://192.168.1.50 hdhomerun-mcp --transport stdio
```

## Example

Returns the tuner's name, model, firmware version and device id; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "hdhomerun-mcp",
        "tool": "hdhomerun_get_discover",
        "arguments": {},
    },
)
```

## Tools by purpose

61 tools; 38 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Find devices | Discover tuners by local broadcast, by a known address or through the cloud, and read the cached result. | none |
| Channel lineup and scanning | Read the channel list, start or cancel a channel scan and set or disable the lineup location. | `hdhomerun_abort_scan`, `hdhomerun_disable_lineup_location`, `hdhomerun_set_lineup_location`, `hdhomerun_start_scan` |
| Tuner status and signal | Read what each tuner is doing, its signal strength and quality, the programs it sees and its debug counters. | none |
| Tuner control | Tune a tuner to a channel, choose its channel map, program, filter and stream target, lock it or release it. | `hdhomerun_set_channel`, `hdhomerun_set_channelmap`, `hdhomerun_set_filter`, `hdhomerun_set_lockkey`, `hdhomerun_set_program`, `hdhomerun_set_target`, `hdhomerun_stop_tuner` |
| Device settings | Read the model, firmware and features, get or set the IR target, read or set any raw setting, or restart the device. | `hdhomerun_restart_device`, `hdhomerun_set_ir_target`, `hdhomerun_set_item` |
| Health checks | Check the device is reachable, authorised and on current firmware, compare its tuner count with Jellyfin, or run every check at once. | none |
| Stream links | Build a live stream address for a channel, or a buffered live TV address from a record engine. | none |
| Recording rules | List, add, change and delete cloud DVR rules for a series or one airing. | `hdhomerun_add_datetime_rule`, `hdhomerun_add_series_rule`, `hdhomerun_change_rule`, `hdhomerun_delete_rule` |
| Recordings and record engine | List and delete recordings, read the record engine's status and ask it to resync. | `hdhomerun_delete_recording`, `hdhomerun_poke_record_engine` |
| Knowledge graph | Load the device, its lineup and the recording rules into the knowledge graph. | `hdhomerun_ingest_device`, `hdhomerun_ingest_lineup`, `hdhomerun_ingest_recording_rules` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `HDHOMERUN_URL` | yes | Address of your tuner on the local network. |
| `HDHOMERUN_DEVICE_AUTH` | no | The device authorisation string used for cloud DVR rules. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
