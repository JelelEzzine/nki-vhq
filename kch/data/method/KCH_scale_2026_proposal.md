# KCH scale 2026: proposed goalposts, for ruling

NKI · KCH global edition (OI v2.0) · 4 October 2026 · CC BY-NC-SA 4.0
Basis: ruling E2 (1st and 99th percentiles of all admissible country-years worldwide, 2005–2024, rounded outward, then frozen).

## Rounding rule (proposed)
- Each bound is rounded outward to a "nice" step of about one twentieth of the draft range.
- Bounds never cross a theoretical limit: 0 for rates and shares, 100 for percentages, 10 for the Cantril ladder.
- Homicide is set in raw units, per 100,000 people, and scored on a log scale.
- Dependencies keep the ±100 cap.

| Sensor | Pillar | Better | Draft (1st–99th pct.) | **KCH scale 2026** | Country-years outside (below / above) |
|---|---|---|---|---|---|
| Social trust (%) | Cohesion | up | 3.2 – 72.8 | **2.5 – 75** | 0.3% / 0% |
| Homicide (per 100,000, log) | Cohesion | down | 0.1 – 57.0 | **0.1 – 60** | 1.6% / 0.8% |
| Unemployment (%) | Cohesion | down | 0.53 – 27.4 | **0 – 28** | 0% / 0.8% |
| Gini | Cohesion | down | 25.0 – 57.6 | **24 – 58** | 0.1% / 1.0% |
| Political stability (WGI 0–100) | Cohesion | up | 22.1 – 93.0 | **20 – 95** | 0.6% / 0.3% |
| Environmental performance (EPI) | Resilience | up | 19.1 – 68.8 | **17.5 – 70** | 0.5% / 0.5% |
| Cereal import dependency (%) | Resilience | down | −100 – 100 | **−100 – 100** | 4.3% / 0% |
| Energy import dependency (%) | Resilience | down | −100 – 100 | **−100 – 100** | 14.9% / 4.7% |
| Renewables, share of final energy (%) | Resilience | up | 0 – 94.2 | **0 – 95** | 0% / 0.6% |
| Integrity (CPI) | Resilience | up | 11 – 89 | **10 – 90** | 0.9% / 0.6% |
| Healthy life expectancy (years) | Felicity | up | 43.8 – 72.1 | **43 – 73** | 0.9% / 0.5% |
| Life satisfaction (0–10) | Felicity | up | 3.01 – 7.58 | **3 – 7.75** | 0.9% / 0.4% |
| Spirituality (% "very important") | Felicity | up | 4.6 – 98.1 | **0 – 100** | 0% / 0% |
| Learning outcomes (HLO) | Felicity | up | 307 – 562 | **300 – 570** | 0% / 0.3% |

Values outside the bounds are capped at 1 or 100 Khalduns.

## Effect of rounding (KCH 2024, 137 economies, Observatory sensor sets)
- Mean change −0.38 Khaldun; range −1.5 to +0.9.
- 54 economies move in rank, none by more than 3 places. Spearman rank correlation 0.9998.
- Tunisia: 39.47 → 39.33 (rank 120 unchanged).

## Points for ruling
- **G1. Rounding rule.** Adopt as above.
- **G2. Energy dependency cap.** 15% of country-years are net exporters beyond −100%, and all score 100. About 5% import more than 100% of their energy use (re-exports, bunkers), and all score 1. Both are intended under E1(b); flagged because they concentrate at the ends.
- **G3. Empirical against theoretical bounds.** SPI uses theoretical bounds where they exist. Using 0–100 for trust, CPI and stability, or 0–10 for life satisfaction, would compress every country into the middle of the scale. Recommendation: empirical bounds, as ruled in E2, except where the rounding reaches the theoretical limit (spirituality 0–100, unemployment 0).
- **G4. Renewables.** The share includes traditional biomass. That is a problem with the indicator's definition, not its goalposts. Parked for the New Indicator (NI).
- **G5. E5.1.** Declare the KCH scale 2026 an external convention (option a), as SPI does.
- **G6. Freeze.** Once confirmed, the goalposts are published with the global edition and never re-estimated.

## Figure
`KCH_vs_GDP_linear_2024.png`: KCH against GDP per person on linear axes. The fitted curve is the same log-linear model that defines the Khaldun Residual, drawn on linear axes, where it bends. Every economy stays in view, and Tunisia sits 10.7 Khalduns below the curve. (The OI v1.0.1 residual of −4.2 was measured against the 13-country line; the two are not comparable.)

Files: `goalposts_round.py`, `KCH_scale_2026_goalposts_proposed.csv/.json`, `KCH2024_draft_vs_rounded.csv`, `fig_kch_vs_gdp_linear.py`.

## Rulings (Jelel, 4 October 2026: "proceed with the recommended choices")
- G1 rounding rule: adopted. G2 energy cap: kept as in E1(b). G3: empirical bounds (E2), theoretical limits only where rounding reaches them.
- G4: parked for the NI. G5 (= E5.1): option (a), the KCH scale 2026 is an external convention. G6: **frozen** as of 4 October 2026.
- The goalposts in `KCH_scale_2026_goalposts_proposed.json` are now the **KCH scale 2026** (copied to `KCH_scale_2026_FROZEN.json`).
