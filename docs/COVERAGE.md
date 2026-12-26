# Coverage report

Every name below is themed. `how` records which rule produced the design.

| directory | names | curated | inferred from name tokens | generic fallback |
|---|---:|---:|---:|---:|
| actions | 4741 | 2509 | 1335 | 897 |
| animations | 1 | 1 | 0 | 0 |
| applets | 233 | 215 | 18 | 0 |
| apps | 1210 | 1207 | 3 | 0 |
| categories | 36 | 36 | 0 | 0 |
| devices | 257 | 254 | 3 | 0 |
| emblems | 83 | 78 | 4 | 1 |
| emotes | 34 | 34 | 0 | 0 |
| mimetypes | 651 | 579 | 72 | 0 |
| places | 230 | 227 | 2 | 1 |
| status | 1087 | 1044 | 28 | 15 |

**Generic fallback names: 914.** Almost all are application-internal toolbar actions (GIMP, Kdenlive, Krita, Gnumeric... brushes, filters, tools) that no general glyph set can describe. They use a neutral `shapes` glyph so they stay on-theme rather than falling through to a foreign icon set. Regenerate with `tools/rebuild.sh`; refine any mapping in `tools/forge/`.
