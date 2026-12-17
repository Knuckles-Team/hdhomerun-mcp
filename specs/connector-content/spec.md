# CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.media.hdhomerun-mcp — hdhomerun-mcp

Owner: hdhomerun-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `hdhomerun-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `hdhomerun-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Planned test: `tests/test_default_content_surfaces.py::test_default_content_lists_skill_and_ontology_resources_and_prompts`.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R002` (recording-rules source reads the served tool's own result) is exercised, **Then** `tests/test_connector_sources.py::test_recording_rules_source_reads_the_served_tool_result_list`.
3. **Given** the packaged ontology modules, **When** the behaviour of row `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R004` (ontology rolls up to core) is exercised, **Then** every class has a path to a core class. Test: `tests/test_ontology_core_rollup.py::test_every_class_rolls_up_to_core`.

### User Story 2 - The pack extends only the core ontology (Priority: P1)

The fleet operator and the engine rely on this behaviour of ``: its pack adds terms under the core ontology and declares no second copy of a core term. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `` connector built from the default branch, **When** `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` runs, **Then** the served Turtle declares none of the listed core terms.

### Edge Cases

- If `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R002` is not met, its proving test fails: recording-rules source reads the served tool's own result.
- If `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R004` is not met, its proving test fails: a class without a path to a core class.

## Requirements

- **FR-001**: Default content. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Recording-rules source reads the served tool's own result. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R002`.
- **FR-003**: Ontology rolls up to core. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R004`.
- **FR-004**: The pack extends only the core ontology. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R005`.
- **FR-005**: Broadcast engineer agent: keep the tuners discoverable, healthy and tuned to the right channels. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R009`.
- **FR-006**: DVR scheduler agent: record the shows people want and keep the recordings tidy. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R010`.
- **FR-007**: HDHomeRun operator agent. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R011`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Planned test: `tests/test_default_content_surfaces.py::test_default_content_lists_skill_and_ontology_resources_and_prompts`. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: `tests/test_connector_sources.py::test_recording_rules_source_reads_the_served_tool_result_list`. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R002`.
- **SC-003**: Every packaged ontology class reaches a core class. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R004`.
- **SC-004**: The served Turtle declares none of the listed core terms. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R005`.
- **SC-005**: The prompt `hdhomerun-mcp-broadcast-engineer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R009`.
- **SC-006**: The prompt `hdhomerun-mcp-dvr-scheduler` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R010`.
- **SC-007**: The prompt `hdhomerun-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R011`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R004` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R005` | plan.md Production caller chain | T-004 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-005 | `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The recording classes join with the classes other fleet connectors serve through the shared media key of the media-library-link contract. Each competency question joins this connector's classes with the classes served by at least two other fleet connectors.

### CQ-1 Which recorded movies are already in a media library?

- Join keys: the media key: the SHA-256 of the kind, the folded title and the release year
- OWL: Recording hasLinkKey LinkKey; hasLinkKey is a sub-property of core:sameMediaItem
- SHACL: every recorded movie with a title and an air date has exactly one media key
- UQL: SELECT ?r ?m WHERE { ?r a core:Recording ; core:sameMediaItem ?m . ?m a core:MediaItem }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:Recording` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.

### CQ-2 Which recorded movies were also downloaded or archived by another connector?

- Join keys: the media key shared by the recording and the downloaded artifact
- OWL: Recording hasLinkKey LinkKey; two items on the same key are core:sameMediaItem
- SHACL: a recorded file names its title and its air date before it takes a key
- UQL: SELECT ?r ?a WHERE { ?r a core:Recording ; core:sameMediaItem ?a . FILTER(?r != ?a) }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:Recording` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.

### CQ-3 Which works are held by a recorder and by more than one library?

- Join keys: the media key shared by every connector that serves the item
- OWL: Recording hasLinkKey LinkKey; the derived core:sameMediaItem is symmetric
- SHACL: a refused key leaves the recording and its other edges in the batch
- UQL: SELECT ?m ?x WHERE { ?m core:sameMediaItem ?x . FILTER(?m != ?x) }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:Recording` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.
