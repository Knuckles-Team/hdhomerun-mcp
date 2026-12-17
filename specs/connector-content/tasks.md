# CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R001 Default content.
- [ ] T002 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R002 Recording-rules source reads the served tool's own result.
- [x] T003 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R004 Ontology rolls up to core.
- [x] T004 [US2] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R005 The pack extends only the core ontology.
- [x] T005 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R006 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T006 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R007 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T007 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008 Declare the peer edge of the media-library-link contract on the recordings source and bind the test.
- [ ] T008 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R009 Broadcast engineer agent: keep the tuners discoverable, healthy and tuned to the right channels.
- [ ] T009 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R010 DVR scheduler agent: record the shows people want and keep the recordings tidy.
- [ ] T010 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R011 HDHomeRun operator agent.
- [ ] T011 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R012 The connector declares what it provides to the core.
- [ ] T012 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R013 Every hand-written tool states its effect: read, write or destructive.
