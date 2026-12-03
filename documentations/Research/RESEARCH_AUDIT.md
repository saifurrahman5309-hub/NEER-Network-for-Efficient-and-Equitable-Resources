# Existing Research Audit

**Audit date:** 2026-12-04

This audit evaluates the claims in the pitch deck, handoffs and `NEER_Research_Report.docx` against the official rules and primary or authoritative sources found during this continuation.

## 1. Claim classifications

| Existing claim | Classification | Evidence / conclusion | Required change |
|---|---|---|---|
| Official theme and judging weights | **Verified** | Directly checked against all 18 pages of the supplied rulebook | Retain; cite pages 7–17 |
| 5.018 million MT fish production, FY2023–24 | **Partially verified** | Repeated by the deck and report; the official DoF 2023–24 yearbook is named but the full PDF was not supplied with this repository | Keep only with DoF 2023–24 source and exact table/page |
| Fisheries 2.53% GDP / 22.26% agricultural GDP / 0.91% foreign exchange | **Unsupported in supplied Phase 1 evidence** | Appears in the research report but no primary table was inspected here | Remove or mark requires official DoF yearbook verification |
| 3.157M fish farmers and 1.829M fishermen | **Unsupported in supplied evidence** | Mentioned in handoffs/report but no source table was supplied | Do not use until exact official table/page is verified |
| Mandal et al. 2024: 0.82% physical loss | **Verified** | Heliyon, 10(15), e35531; open full text via PMC; study in Barishal and Chattogram divisions, 1,132 respondents | Retain with marine-scope and QLAM caveat |
| Mandal et al. 2024: 6.41% market loss | **Verified** | Confirmed in the article abstract and methods; it combines quality/market-force depreciation | Retain with definition, not as physical loss |
| US$228.52/tonne monetary loss | **Verified for study** | Confirmed in Heliyon article abstract | Label as study estimate and not current national cost |
| US$151M annual marine loss | **Verified for study** | Confirmed in article abstract | Retain only with marine scope, study year and calculation caveats |
| 643 fishers / 17.75% PHL in a 2025 study | **Unsupported / requires full text** | DOI `10.1016/j.fishres.2024.107198` exists and was published in 2025; OpenAlex confirms the title and 2025 publication; the 643 and 17.75 numbers were not verified in accessible full text | Remove from public claims until full article/abstract is obtained |
| 2026 Greater Sylhet: 10% farmer / 12% trader PHL | **Verified** | Open-access PMC article, DOI `10.1002/fsn3.71809`; 65 farmers, 95 sellers/retailers/wholesalers and 60 consumers; field visits March-August 2023 | Retain as location- and method-specific; explain 10%/12% totals physical + quality + market losses |
| Acharjee et al. 2023 fish value-chain study | **Verified in bibliographic form** | DOI `10.1111/jwas.12941`; 2023 Wiley/Journal of World Aquaculture Society; first author and sample claim require reading full text | Retain a cautiously worded value-chain analysis; verify exact districts and sample in full text |
| 200 farmers / 212 market actors / 2018 data | **Partially verified** | Bibliographic identity and 2018-data history appear in project summaries; exact full-text table has not been extracted | Mark as needs table verification before price or margin reuse |
| Digital access: 36.5% rural / 71.4% urban internet use | **Unsupported in accessible Phase 1 sources** | Cited secondary report, but no primary BBS table was supplied or downloaded | Remove or label as requires primary BBS 2024–25 table |
| 89.6% mobile use / 65.6% ownership / 59.2% internet use / 75.1% smartphone households | **Unsupported / contradictory lead** | From handoff summaries, exact April-June 2026 source/tables not supplied | Do not use |
| BTRC internet penetration 74.52% / fixed 8.48% / mobile 66.05% | **Unsupported** | No official BTRC release or table was supplied | Do not use in public report |
| FOAB is a direct competitor/overlap | **Verified** | Official FOAB page documents a BPC/FOAB-funded pilot with DoF Khulna and Vento, shrimp/prawn traceability, QR, central database and Dumuria/Chakaria activity | Retain and compare only documented capabilities |
| FOAB lacks transaction reconciliation/dispute features | **Unsupported** | FOAB public page describes farm, traceability and export records but does not establish what is absent | Remove; compare only known features |
| Macher Gari as historical fish transport coordination | **Partially verified** | Project is referenced in CGAIR and project summaries, but no primary current page was accessible | Label historical/adjacent; verify current status and exact figures before reuse |
| BongoAgro commercial deployment and impact | **Unsupported** | Project archive summaries exist, but no independent deployment or impact evaluation was found in supplied evidence | Label academic/project concept; remove 15–20%/12–18% impact claims |
| NEER is first in Bangladesh | **Rejected** | Directly contradicted by FOAB and existing substitutes | Remove |
| All middlemen are harmful | **Misinterpreted** | Existing academic evidence describes bepari, paikar and aratdar aggregation, weighing, bagging and facilitation roles | Reframe around disputes, role, cost and value-added services |
| NEER prevents all post-harvest loss | **Unsupported / overclaim** | No NEER operational evidence | Replace with “could support measurement and coordination” |
| Bangla voice-to-batch is implemented | **Misclassified** | HTML has browser speech APIs; no structured extraction exists | Mark as proposed/future |
| Booth, USSD and real SMS are implemented | **Misclassified** | No booth/USSD/SMS implementation exists in HTML | Mark future/simulated |
| QR in demo is production traceability | **Misclassified** | Demo generates a visual SVG-like payload only | Mark simulated; scanner/lookup not verified |
| LocalStorage demo has a real backend | **Rejected** | Source inspection confirms browser-only storage | Mark prototype behavior only |
| Basic fisher access should be free | **Working hypothesis / current design decision** | Repeated consistently and aligned with inclusive access; no payer evidence | Retain as proposed principle, not market fact |
| Fixed fee per batch avoids inflation | **Working hypothesis** | Logically preferable but not tested with agents or buyers | Retain for pricing interviews, not as proven fact |

## 2. Statistical findings requiring correction

1. **Do not average loss rates.** The 0.82%, 6.41%, 10%, 12% and 17.75% figures use different samples and, in several cases, different categories or denominators.
2. **Do not present national fish-production or loss figures from limited marine or Greater Sylhet samples.**
3. **Do not convert aratdar gross value addition into net profit.** Marketing costs must be deducted.
4. **Do not describe internet access as fisher-specific.** Existing BBS/World Bank summaries are population-level.
5. **Do not describe 17.75% from the 2025/2024 publication as verified.** The DOI and title are confirmed, but the exact sample and denominator are not accessible in this report.

## 3. Change log

### Retain

- Marine-scope 0.82% physical and 6.41% market loss figures from Mandal et al. 2024.
- Greater Sylhet 10%/12% study with full sample and geography caveats.
- FOAB official traceability pilot details.
- Value-chain roles of bepari, paikar, aratdar and retailer.
- Inclusive assisted-access design.

### Correct

- Label all loss figures as study-specific.
- Use “record and coordinate” rather than “prevent/fix” as the current solution claim.
- Replace “BongoAgro competitor impact” with “project concept with unverified deployment”.
- Replace fisher digital-inclusion assumptions with assisted-access design and local evidence needs.

### Remove

- First-platform claims.
- Guaranteed freshness or spoilage-prediction claims.
- National claim from 17.75%, 10%, 12%, 0.82%, or 6.41%.
- Unverified BBS/BTRC/World Bank exact mobile or broadband percentages until primary tables are retrieved.
- Grant or institutional funding as recurring revenue evidence.

### Investigate further

- DoF 2023–24 and 2024–25 official yearbook.
- 2025 Fisheries Research article full text.
- 2023 Acharjee full text and exact sample geography.
- BBS ICT 2024–25 primary report.
- Macher Gari current status and exact activity/results.
- FOAB transaction reconciliation and user roles.
