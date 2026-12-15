# 🎨 Winter Aerospace visual style

A year-round dark-blue theme with subtle winter and Christmas-inspired accents. Adapted from the shared Darsh Shah learning repository convention: colors communicate semantic roles, with explicit labels and accessible contrast.

| Role | Color |
| --- | --- |
| Main background | `#244362` |
| Panel background | `#304e6b` |
| Processing and integration | Powder blue `#b9d5ed` |
| Storage and evidence | Powder blue; use explicit evidence labels |
| Verified outcomes | Soft sage `#b2d8c4` |
| Passing chart fill | Muted evergreen `#8fbea5` |
| Pending / decisions | Champagne gold `#e4d0a9` |
| GenAI / model | Lavender `#c9bce7` |
| Failure text | Soft cranberry `#efb8c3` |
| Failure chart fill | Dusty cranberry `#d99eab` |
| Primary text | Frost white `#f0f5fa` |
| Secondary text | Blue gray `#d9e5ef` |

Use semantic labels in addition to color. Keep data and limitations unchanged when restyling. Use dark text on light filled bars and light text on dark panels. Preserve the distinction between verified results and proposed work. Avoid seasonal decorations in technical figures and invented comparative data. New diagrams should follow the role-based conventions of the learning projects while retaining this PX4-specific palette. 

## Current README dashboard (2026-12-14)

Use local accessible SVG assets with fixed viewBox, role, title and description. Current dashboard, BRI architecture, V2.1 governance architecture, decision and qualitative charts, safety findings, CI/CD evidence flow and roadmap use the same palette. Update status and measured data together; keep older assets and chronological README in Git history. Avoid treating historical pending states as current. All new visuals are source-controlled; no external image dependency beyond status badges.
