# CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R001 Default content.
- [ ] T002 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R002 Recording-rules source reads the served tool's own result.
- [x] T003 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R004 Ontology rolls up to core.
- [x] T004 [US2] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R005 The pack extends only the core ontology.
- [x] T005 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R006 Serve the scion-sdk 0.17 line: move the pin, relock, and bind the test.
- [ ] T006 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R007 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T007 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R008 Declare the peer edge of the media-library-link contract on the recordings source and bind the test.
- [ ] T008 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R009 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T009 [US1] CONN-HDHOMERUN-MCP-CONNECTOR-CONTENT-R010 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
