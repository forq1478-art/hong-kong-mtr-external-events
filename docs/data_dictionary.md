# Data dictionary

This dictionary describes the private archival JSONL tables. One line represents one object. Object sections can have different fields by product. Null, absent values, empty strings and empty lists retain their original representations. The public repository documents the schema and provides aggregate statistics.

| Field | Observed type | Meaning |
| --- | --- | --- |
| `_release.row_id` | string | Unique package row key. The prefix identifies the table and the suffix is its one-based row ordinal. |
| `_release.source_file` | string | Relative path in the archival input tree. |
| `_release.source_row` | integer | One-based row ordinal within the source array, or 1 for a standalone JSON object. |
| `_release.group` | string | Saved expansion folder label. Some labels differ from timestamp month. |
| `event_id` | string | Original ID. May repeat across rows. |
| `canonical_event_id` | null | Intended canonical identifier. No values populate this field in the packaged tables. |
| `source.source_name` | string | Archived publisher/source name. Spelling and variants are retained. |
| `source.source_type` | string | Original source category. |
| `source.source_url` | string | Archived source reference, sometimes an institutional home page. |
| `source.title` | string | Source or generated event title. |
| `source.publish_time` | string, null | Archived publication time for static records. Expansion writes the simulated timestamp here. |
| `source.collected_at` | string | Archived collection timestamp as supplied. |
| `source.source_reliability` | number, null | Source reliability estimate carried in the input. |
| `time.start_time` | string, null | Archived start estimate or slot start. |
| `time.end_time` | string, null | Archived end estimate or slot end. |
| `time.available_at` | string, null | Recorded availability time where supplied. Expansion writes the simulated timestamp here. |
| `time.time_granularity` | string | Original precision/granularity label. Use elapsed minutes for expansion spacing. |
| `event.event_type` | string | Original coarse category. Tagged inputs and expansion use the eight-category list in the methodology. |
| `event.subtype` | string, null | Original subtype. This includes daily and regional weather reports and warning families. |
| `event.severity_text` | string | Original severity descriptor. |
| `event.severity_score` | integer | Coded severity. Weather placeholder rows can be zero. Replay normalizes by five. |
| `event.direction_of_effect` | string | Source classification of the expected direction or kind of effect. |
| `event.impact_tags` | array | Archived impact descriptors. |
| `event.control_state` | string | Rule-based control-state tag when supplied. |
| `location.city` | string | City name supplied by the source pipeline. |
| `location.district` | string, null | District or region where available. |
| `location.venue` | string, null | Venue or station/site name where available. |
| `location.affected_lines` | array | Recorded affected lines. |
| `location.affected_stations` | array | Recorded affected stations. |
| `location.spatial_scope` | string | Original spatial coverage category. |
| `location.scope_score` | integer | Coded spatial scope. Replay normalizes by five. |
| `text.description` | string | Archived description. Expanded rows append a template reporting simulated state. |
| `text.evidence` | array | Supporting evidence retained from the input, potentially including publisher text. |
| `text.language` | string, null | Language label supplied by the original pipeline. |
| `quality.extraction_confidence` | number, null | Original confidence estimate. |
| `quality.is_relevant` | boolean | Archived relevance judgment. All flags are preserved. |
| `quality.needs_human_review` | boolean | Archived review flag. A false value does not record an independent manual verification. |
| `temporal.expanded` | boolean | Simulated state indicator. |
| `temporal.expanded_from` | string | Original event ID. This alone is an ambiguous join key. |
| `temporal.expanded_id` | string | Unique stored expansion ID formed from the original ID and a sequence suffix. |
| `temporal.timestamp` | string | Simulated timestamp. |
| `temporal.elapsed_minutes` | integer | Minutes from expansion start. |
| `temporal.life_stage` | string | Model state: Peak, Recovery or Resolved. |
| `temporal.persistence_weight` | number | Exponential persistence term stored to three decimals. |
| `temporal.impact_score` | number | Weighted model score for severity, persistence and scope. |

Timestamp strings retain any explicit offsets. Offset-less strings are source wall-clock values. The verification report shows wall-clock bounds and counts timestamps with and without an offset. Some input start times fall outside the nominal collection months. For weather warnings, IDs containing `_ACTIVE_30M_` denote active slots, and `_NONE_30M_` denotes a generated placeholder. These placeholders cover the operating windows represented in the archive.
