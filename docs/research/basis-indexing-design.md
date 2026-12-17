# Compact basis index for legacy entries

Prototype format only. It encodes already approved amounts; it does not compute tax basis, select lots, or decide a reporting value. Keep underlying lot data and any accounting histories available to authorized systems.

For each legacy entry and currency, represent a **bounded** set of aggregate categories as a map, with the basis type as the key and a decimal string as the value. This makes duplicate category keys invalid and avoids a second cursor when fetching the category summary for one entry. It does not eliminate pagination across entry records or underlying lots.

Example prototype: `{"version":1,"currency":"USD","basis":{"example-adjusted":"1234.56","example-original":"1200.00"}}`. These are synthetic category names, not a proposed production enum. Reserve absent for unknown or inapplicable and explicit `"0.00"` for verified zero. Do not silently merge unlike currencies, round during migration, or replace individual lot identities with totals. Define signed adjustments, precision, currency policy, and approved type names before rolling out a format.

The [prototype schema](basis-index.schema.json) describes the wire shape. A migration should compare authorized local synthetic records and reconcile exact decimal amounts per type before any production enablement. Detect duplicate source keys before JSON decoding; some parsers otherwise keep the last value. Keep the old read path until category totals, currency separation, partial data, and fallback are verified.
