# KCH Index, global edition v1 (2011–2024): reproducibility files

Neo-Khaldunian Institute (NKI), Tunis. License: CC BY-NC-SA 4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0).

These files are byte-identical copies of the corresponding files in the KCH deposit v3.0 (October 2026). `SHA256SUMS.txt` lists their checksums, taken from the deposit's own checksum list.

| Path | Content |
|---|---|
| `data/kch_global_edition_v1_2011_2024.csv` | KCH and pillar scores (Cohesion, Resilience, Felicity) in Khalduns, 139 economies, 2011–2024 |
| `data/kch_global_panel_long_v1.csv` | Sensor-level panel: raw value, provenance class, data age, admissibility and score for every economy-sensor-year |
| `data/world_data_global_v1.json` | The dataset behind the KCH World Observatory |
| `method/KCH_scale_2026.json` | Frozen goalposts of the KCH scale 2026 (frozen 4 October 2026), amendment A1 included |
| `method/KCH_scale_2026_proposal.md` | The goalpost rule and its rulings |
| `scripts/` | Panel construction: `g_raw_v2.py` (raw layer), `g_build.py` (panel and admission), `build_world.py` (Observatory dataset) |

Reference specification: Ezzine, J. (2026). The Khaldunian Civilization Health (KCH) Index: Theory, Specification and Validation of a Post-GDP Measure of Civilizational Health. NKI Working Paper WP-2026-04, preprint v1.0. DOI: 10.13140/RG.2.2.14233.66407

Source data (World Bank, WHO, FAO, ILO, UNODC, Yale EPI, Transparency International, World Happiness Report, Ember and the Energy Institute via Our World in Data, WVS/EVS) are not redistributed here; `g_raw_v2.py` documents where each comes from. All analyses built on these files are cross-sectional or descriptive; none is a causal estimate.
