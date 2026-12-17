"""What HDHomeRun provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Check and control an HDHomeRun TV tuner on your network: find it, read its "
        "channel lineup and signal, scan for channels, and manage cloud DVR recordings."
    ),
    asks=(
        "Which HDHomeRun devices are on my network, and what firmware is each running?",
        "What is the signal strength and quality on channels 5.1 and 7.1?",
        "Record every new episode of this series and show me which recordings I already have.",
    ),
    example=ProfileExample(
        tool="hdhomerun_get_discover",
        arguments={},
        text="Returns the tuner's name, model, firmware version and device id; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Find devices",
            can_do="Discover tuners by local broadcast, by a known address or through the cloud, and read the cached result.",
            tools=(
                "hdhomerun_discover_*",
                "hdhomerun_get_discover",
                "hdhomerun_read_discovery_cache",
                "hdhomerun_check_discovery_cache_freshness",
            ),
        ),
        ProfilePurpose(
            purpose="Channel lineup and scanning",
            can_do="Read the channel list, start or cancel a channel scan and set or disable the lineup location.",
            tools=(
                "hdhomerun_get_lineup",
                "hdhomerun_get_lineup_status",
                "hdhomerun_start_scan",
                "hdhomerun_abort_scan",
                "hdhomerun_set_lineup_location",
                "hdhomerun_disable_lineup_location",
            ),
        ),
        ProfilePurpose(
            purpose="Tuner status and signal",
            can_do="Read what each tuner is doing, its signal strength and quality, the programs it sees and its debug counters.",
            tools=(
                "hdhomerun_get_tuner_status",
                "hdhomerun_get_tuner_streaminfo",
                "hdhomerun_get_tuner_vstatus",
                "hdhomerun_get_tuner_debug",
                "hdhomerun_parse_tuner_status",
                "hdhomerun_check_signal_strength",
            ),
        ),
        ProfilePurpose(
            purpose="Tuner control",
            can_do="Tune a tuner to a channel, choose its channel map, program, filter and stream target, lock it or release it.",
            tools=(
                "hdhomerun_get_channel",
                "hdhomerun_set_channel",
                "hdhomerun_get_channelmap",
                "hdhomerun_set_channelmap",
                "hdhomerun_get_filter",
                "hdhomerun_set_filter",
                "hdhomerun_get_program",
                "hdhomerun_set_program",
                "hdhomerun_get_target",
                "hdhomerun_set_target",
                "hdhomerun_get_lockkey",
                "hdhomerun_set_lockkey",
                "hdhomerun_stop_tuner",
            ),
        ),
        ProfilePurpose(
            purpose="Device settings",
            can_do="Read the model, firmware and features, get or set the IR target, read or set any raw setting, or restart the device.",
            tools=(
                "hdhomerun_get_sys_*",
                "hdhomerun_get_help",
                "hdhomerun_get_ir_target",
                "hdhomerun_set_ir_target",
                "hdhomerun_get_item",
                "hdhomerun_set_item",
                "hdhomerun_restart_device",
            ),
        ),
        ProfilePurpose(
            purpose="Health checks",
            can_do="Check the device is reachable, authorised and on current firmware, compare its tuner count with Jellyfin, or run every check at once.",
            tools=(
                "hdhomerun_check_device_auth",
                "hdhomerun_check_device_reachable",
                "hdhomerun_check_firmware_model",
                "hdhomerun_check_tuner_count_vs_jellyfin",
                "hdhomerun_run_doctor",
            ),
        ),
        ProfilePurpose(
            purpose="Stream links",
            can_do="Build a live stream address for a channel, or a buffered live TV address from a record engine.",
            tools=("hdhomerun_build_stream_url", "hdhomerun_build_live_tv_url"),
        ),
        ProfilePurpose(
            purpose="Recording rules",
            can_do="List, add, change and delete cloud DVR rules for a series or one airing.",
            tools=(
                "hdhomerun_list_recording_rules",
                "hdhomerun_add_series_rule",
                "hdhomerun_add_datetime_rule",
                "hdhomerun_change_rule",
                "hdhomerun_delete_rule",
            ),
        ),
        ProfilePurpose(
            purpose="Recordings and record engine",
            can_do="List and delete recordings, read the record engine's status and ask it to resync.",
            tools=(
                "hdhomerun_get_recorded_files",
                "hdhomerun_delete_recording",
                "hdhomerun_get_record_engine_status",
                "hdhomerun_poke_record_engine",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load the device, its lineup and the recording rules into the knowledge graph.",
            tools=("hdhomerun_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="HDHOMERUN_URL",
            required=True,
            meaning="Address of your tuner on the local network.",
            example="http://192.168.1.50",
        ),
        ProfileSetting(
            name="HDHOMERUN_DEVICE_AUTH",
            required=False,
            meaning="The device authorisation string used for cloud DVR rules.",
            example="your-device-auth",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="HDHomeRun",
    profile=PROFILE,
    dashboard=DashboardCard(
        widget_type="hdhomerun",
        name="HDHomeRun",
        category="Media",
        icon="tv",
        env_prefix="HDHOMERUN",
    ),
)
