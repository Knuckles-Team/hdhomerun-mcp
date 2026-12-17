# Configuration, trust, and privacy

This page is the operator contract for `hdhomerun-mcp`. Package-specific
endpoint, authentication, tool-toggle, and model settings remain documented in
the repository README and the installed command's `--help` output. Runtime
values must be injected by the launcher; they do not belong in source, packaged
skill content, traces, or generated reports.

## Capability configuration

The current capability surface is defined by three versioned artifacts:

- the action-routed MCP tools described in the README and `docs/usage.md`;
- the compact canonical skill plus any specialist `WORKFLOW.md` procedures;
- `connector_manifest.yml` and its ontology, mappings, shapes, fixtures,
  migrations, tool-schema fingerprints, and certification metadata.

Treat those artifacts as a unit during release and deployment. Do not enable a
skill whose certification or tool-schema fingerprint does not match the
installed package. Use the compact/intent-oriented tool surface for delegated
agents; expose verbose per-operation tools only for compatibility or debugging.

## Device settings

| Setting | Default | Meaning |
|---|---|---|
| `HDHOMERUN_URL` | `http://hdhomerun.local` | Base URL of the tuner (or record engine). Required in practice: set it to the device address. |
| `HDHOMERUN_DEVICE_AUTH` | unset | The device's `DeviceAuth` string. Only the SiliconDust cloud recording-rules calls need it; the device reports its current value in `discover.json`, and a stale string is reported by the `device_auth` doctor check. |
| `HDHOMERUN_TLS_PROFILE` / `HDHOMERUN_TLS_PROFILE_REF` | unset | Named outbound TLS profile (or a reference to it). It only matters for the SiliconDust cloud API; local tuners speak plain HTTP. Verification is always on and cannot be disabled. |

Per-domain tool toggles are `HTTPTOOL`, `DISCOVERYTOOL`, `DVRTOOL`, `CONFIGTOOL`
and `DOCTORTOOL`; a domain is enabled unless its toggle is set false.

## Doctor checks

`hdhomerun_run_doctor` (or `client.run_doctor()`) runs every check and returns
`{"overall": "pass" | "warn" | "fail", "checks": [...]}`. Each check reports
`pass`, `warn`, `fail` or `skip`, and a failing or warning check carries an
`action` with the next step.

| Check | What it looks at |
|---|---|
| `device_reachable` | The device answers `discover.json`. If it does not, the firmware, Jellyfin and `DeviceAuth` checks are skipped. |
| `firmware_model` | Model number, firmware name and version, and tuner count are present. |
| `tuner_count_vs_jellyfin` | The tuner count matches a paired Jellyfin server (needs a Jellyfin URL and API key). |
| `device_auth` | `discover.json` carries a `DeviceAuth` value; with cloud validation requested it is also tried against the cloud recording-rules API. |
| `signal_strength` | Signal of the channels you pass in `signal_channels`; skipped when none are given. |
| `discovery_cache_freshness` | The cached discovery result exists and is not stale, in case the device was given a new address. |

## Runtime values and secrets

- Supply service endpoints, tenant identifiers, credentials, and model keys
  through environment variables or a mounted secret provider.
- Use non-personal agent aliases and opaque tenant/correlation identifiers.
- Keep developer directories, workstation names, and deployment hostnames out
  of checked-in configuration.
- Bind network transports to an explicitly chosen interface and require the
  deployment's MCP authentication policy before accepting remote traffic.
- Enable optional agent, embedding, evolution, or observability features only
  when their dependencies and backends are configured and healthy.

The checked-in examples use `localhost` for loopback-only development and
`example.invalid` for replaceable network endpoints. Neither value is a
production default.

## TLS trust

Certificate verification is required. For a private certificate authority,
mount a PEM bundle containing the required intermediate and root certificates,
then configure the client environment with `SSL_CERT_FILE` and, for
Requests-compatible clients, `REQUESTS_CA_BUNDLE`. When `uvx` must use the
native platform trust store while resolving packages, set `UV_NATIVE_TLS=true`.

Do not disable verification to work around an incomplete server chain. Keep CA
bundle locations environment-configured and stable for the runtime; never embed
a workstation path or certificate material in MCP configuration.

## Privacy and data governance

The default observability posture is metadata-only. Do not persist prompts,
message bodies, tool inputs/results, document content, raw traces, credentials,
local paths, hostnames, or personal identity unless an approved data contract
explicitly requires it. Keep Langfuse or OTLP content capture disabled unless a
reviewed retention and access policy authorizes it.

When connector ingestion is enabled, each change must carry tenant, ACL,
classification, retention, provenance, and checkpoint/delta metadata. Reject or
quarantine records that cannot satisfy that contract; never silently widen a
tenant scope. Logs and reports should contain counts, status, and opaque
references only.

## Deployment verification

1. Validate the capability bundle and skill metadata against the installed tool
   schemas.
2. Confirm required secrets are present without printing their values.
3. Check the complete TLS chain with certificate verification enabled.
4. Exercise health/readiness and one least-privilege read operation.
5. Confirm traces arrive under the expected opaque tenant/run identifiers and
   contain no captured content.
6. Record only sanitized pass/fail evidence and version identifiers.
