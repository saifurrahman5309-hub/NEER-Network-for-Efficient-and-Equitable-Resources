# CLAUDE HANDOFF — NEER Research Continuation
**Prepared:** 4 December 2026  
**Project:** NEER (নীর) | **Team:** HIGH_LATENCY  
**Hackathon:** Aethermind 2026  
**Purpose:** Continue and deepen the research without making the user repeat project context.

---

## 1. Read these project files first

The user has already supplied these files in their ChatGPT Library. Do not ask them to re-upload:

1. `NEER_Master_Handoff_ChatGPT_Claude_v3.md` — primary consolidated context; read in full.
2. `Aethermind 2026 Official Rulebook.pdf` — authoritative competition rules. If it conflicts with a handoff summary, follow the PDF or ask the organizers.
3. `NEER_HIGH_LATENCY_Pitch_Deck.pdf` — current seven-slide baseline.
4. `NEER-Intelligence-Demo.html` — current frontend demo; inspect actual code before claiming a feature exists.
5. `NEER_Aethermind_Handoff.md` and `NEER_AI_Handoff_Brief_ChatGPT_Claude.md` — supplementary context.

The user has also provided a research report named `NEER_Research_Report.docx`. Treat it as a starting synthesis, not as a substitute for checking primary sources.

## 2. Identity and decisions — do not change

- Aethermind is the hackathon name. NEER (নীর) is the team project.
- Team name: HIGH_LATENCY.
- The earlier name CatchCare is historical only. Use NEER in current materials.
- Do not recommend switching to PakaKotha; the team has already committed to the fisheries project.
- Do not include university/department details in pitch materials unless the user explicitly asks.
- Independent NEER agents are service-access intermediaries, not buyers, collectors or traders.
- Do not assume every fisher owns a smartphone, has broadband, can read forms or has strong digital literacy.
- Do not portray all intermediaries as exploitative. Collectors, paikers, aratdars and traders may provide aggregation, transport, storage, credit and market access.
- Do not claim NEER is Bangladesh’s first fisheries traceability system.
- Do not claim a partnership with DoF, BRAC, WorldFish, NGOs or any other institution unless documented.
- Do not claim national coverage, operational booths, live USSD/IVR, government certification, actual sensor integrations or measured impact unless proven.

## 3. Product thesis

NEER should be positioned as an **assisted-access transaction-accountability and operational-coordination layer for fisheries supply chains**.

Core workflow:
1. Agent-assisted creation of a fish batch.
2. Producer read-back/confirmation.
3. Dispatch and receipt confirmation at each handoff.
4. Quantity reconciliation with a reason for variance.
5. Issue reporting (e.g., ice, storage or transport need).
6. Service response and outcome recorded against the batch.

NEER records and coordinates; it does not itself provide cold storage, ice, transport or guarantee freshness.

### Access architecture
- Tier 1 default: independent community agent using their own smartphone.
- Tier 2: targeted assisted-access booth hosted at an existing market, Union Digital Centre or community facility, connected to a remote human agent.
- Tier 3: solar/battery/satellite only where a site audit proves it is needed.
- USSD/IVR are future integrations unless an actual working service is demonstrated.
- Booth sensors may wake the display only. Never auto-activate mic, camera or calls.
- Digital scale may support weight capture. Temperature is a handling indicator, not freshness certification.

## 4. Current prototype truth

Based on the project handoff, the supplied HTML is a frontend demonstration using localStorage and simulated role/workflow behavior. It has no real backend, database, authentication, external API, live provider dispatch, USSD, SMS or telephony. “NEER Intelligence” is rules-based; optional browser speech features do not constitute a production AI assistant.

**Inspect the actual HTML before making feature claims.** Clearly label every feature as:
- implemented in the supplied demo;
- simulated in the demo;
- proposed for build;
- future roadmap;
- unknown/not verified.

Do not state that the current demo has real AI. A credible future AI feature is Bangla voice-to-batch:
- spoken Bangla input;
- speech-to-text;
- AI extraction into candidate fields (species, weight, location, time);
- deterministic validation;
- Bangla read-back;
- agent and producer confirmation before saving.
The model must not invent missing fields. Use deterministic code for validation, permissions, calculations and audit trails.

## 5. Judging and hard constraints

The master handoff records Round 1 scoring:
- Problem statement & solution fit: 30%
- Market research & target audience: 25%
- Business model & scalability: 20%
- Technical feasibility & frontend mockup: 15%
- UN SDG alignment: 10%

Demo Day scoring:
- Working Product: 35%
- Business Model/Scalability/Practicality: 30%
- AI Integration: 15%
- Real Problem/SDG: 10%
- Presentation: 10%

The handoff records Round 1 deliverables as a seven-slide PDF and a public/unlisted video up to three minutes. It records the build period as 11–20 December 2026 and says backend/database/API/AI/ML work must not begin before 11 December 2026 at 12:00 PM. It also records per-coder GitHub commits on at least 8 of 10 build days. **Recheck exact wording in the official rulebook PDF before advising or changing code.**

## 6. Research findings already assembled — starting point, not final truth

### Sector
- DoF Yearbook 2023–24 reports approximately 5.018 million MT total fish production.
- DoF’s official statistics portal lists the 2024–25 yearbook; a secondary compilation reports about 5.11 million MT for FY2024–25. Verify the exact figure/table directly in the official yearbook before using.
- DoF 2023–24 summary actor counts: 3,157,821 fish farmers and 1,829,932 fishermen. These are broad population counts, not NEER’s TAM.

### Loss studies — keep definitions separate
1. Mandal et al. (2024), Heliyon, DOI 10.1016/j.heliyon.2024.e35531. Marine fisheries; QLAM; 1,132 fishers/traders; data Oct 2019–Mar 2021. Physical loss 0.82%; market loss 6.41%; US$228.52/ton; estimated annual marine PHL US$151m. Causes include inadequate ice, insulated containers/storage, delayed marketing, time in net and oversupply.
2. Separate 2025 Fisheries Research study: 643 fishers in two coastal divisions; total PHL reported 17.75% of total catch; physical and market losses are 9.86% and 90.14% shares of the measured loss, not extra percentage points of catch. Do not compare directly with Study 1 without discussing definitions.
3. Greater Sylhet freshwater/small-scale study (2026): 65 farmers, 95 sellers, 60 consumers; field visits Mar–Aug 2023. Average PHL about 10% for farmers and 12% for traders across physical, quality and market loss categories. Location- and sample-specific.

Never average these rates or call them one national PHL figure.

### Digital access
BBS ICT Application and Use Survey 2024–25 figures cited in a government policy framework: rural individual internet use 36.5%, urban 71.4%; rural mobile ownership 61.3%, mobile use 90.2%; household smartphone ownership 66.7% rural and 77.8% urban. These are population-level indicators, not fisheries-worker-specific statistics. Historical BIGD 2019 digital-literacy research can be used only with an explicit date caveat.

### Value chain
Acharjee et al. 2023 study: 200 fish farmers and 212 market actors in Mymensingh, Jessore and Dhaka; data from 2018. Intermediaries perform aggregation, transport, distribution and market-facilitation functions. Gross value addition is not net margin; deduct marketing costs. Do not reuse 2018 species-specific values as current prices.

### Competitors and adjacent solutions
- FOAB Smart Fisheries E-Traceability: direct overlap in shrimp/prawn farm-to-processing provenance, QR and centralized records. FOAB says funded by FOAB/BPC, collaboration with DoF Khulna Division, technical support Vento Technology; pilot geography includes Dumuria and Chakaria. Do not claim NEER is first or FOAB lacks features without hands-on review.
- Macher Gari: WorldFish/M-World fish-transport ride-sharing initiative; assisted app/call-centre access. CGIAR record reports 1,723 farmers and 25 nursery owners, 302 trips, 172 MT fish; historical programme period ended May 2022. Adjacent, not direct traceability competitor.
- BongoAgro: IUB repository entry (Sep 2025) describes a fisheries app concept with prices, weather, IoT cold storage and expert advice/offline support. Abstract claims spoilage/income improvements, but independent evaluation and commercial deployment are not established.
- Substitutes: paper notebooks, receipts, phone calls, messaging groups, buyer networks, DAM price portal and existing trader accounting.
- Do not present “Digital MachHaat” as a verified competitor unless a real source is found.

## 7. Business model hypothesis

Likely primary payers to test: wholesalers/commercial buyers, processors/exporters, collection centres/trading businesses. Secondary: service providers if NEER delivers measurable value; NGOs/government/development programmes may fund time-limited pilots, not necessarily recurring operations.

- Keep basic fisher/farmer access free.
- Test B2B subscription, fixed fee per completed verified batch, and hybrid pricing.
- Agent earns a fixed fee for completed verified service, not merely creating a batch.
- Avoid percentage-of-sale commissions unless research supports them.
- Do not invent BDT prices.

Formulas:
- Contribution per batch = revenue per batch − variable cost per batch.
- Break-even batches/month = monthly fixed costs ÷ contribution per batch.
- Agent net earnings = verified service fees − operating costs.
- Booth cost per completed session = monthly booth operating cost ÷ completed sessions.

Core commercial question: **Will businesses pay enough for reliable transaction records, lower dispute/administration costs and better operational coordination to fund an inclusive access network for fishers?**

## 8. SDG and measurement

Primary: SDG 12.3 (reduce food loss along production/supply chains).
Supporting: SDG 2.3 (small-scale producer productivity/income) and SDG 8.3 (productive activities/MSMEs).

Measure separately:
- physical loss (kg);
- quality downgrade (kg/value);
- market-related price loss;
- dispatch/receipt variance;
- producer net sale value/kg;
- rescue response and resolution time;
- producer-confirmed batches, two-sided handoffs and repeat use;
- agent net earnings, cost per verified transaction, booth uptime and cost per session.

Do not claim impact before a properly measured pilot.

## 9. What remains to research — do this next

Prioritize evidence that can change a decision. Do not just accumulate general sector facts.

### Priority A — official source verification
1. Download and inspect DoF Yearbook 2024–25; verify total production, production by inland capture/culture/marine, actor counts and table/page numbers.
2. Verify the 2025 marine PHL paper’s DOI, full method, definitions, sample, geography and whether 17.75% denominator is total catch.
3. Verify the 2026 Greater Sylhet freshwater PHL paper’s full citation, definitions, sample selection and limitations.
4. Retrieve the full Acharjee et al. 2023 paper and verify its bibliography and actor-margin tables.
5. Retrieve the original BBS ICT 2024–25 report and cite exact table/page, not only secondary policy documents.

### Priority B — competitor testing
Hands-on review FOAB’s portal/app and document:
- user roles, workflow, traceability fields, QR behavior;
- whether transaction handoffs, quantity reconciliation, dispute workflow and assisted access exist;
- geography and current status;
- what is evidenced vs not documented.
Review BongoAgro as an academic/project concept; verify whether it was deployed. Establish Macher Gari’s historical status. Search for other Bangladesh fisheries platforms only with verifiable evidence. Build a matrix with “documented”, “not documented in reviewed source”, and “not verified”—never convert absence of evidence into proof of absence.

### Priority C — field research instruments
Create a concise interview guide and observation sheet for:
- fishers/farmers;
- collectors/traders;
- buyers/wholesalers;
- ice/storage/transport providers;
- independent community agents.
Start with 25 discovery interviews: 8 producers, 4 collectors/traders, 3 buyers, 3 service providers, 4 potential agents, 3 fisheries/development-sector representatives. These are targets, not completed interviews. User must supply actual notes before findings are reported.
Trace one real lot end-to-end. Record species/grade, quantity, time, price, ice/transport/storage events, who recorded each handoff, and where records differ. Obtain consent and anonymize identities; do not collect real NID.

### Priority D — payer and market sizing
- Interview 8–10 buyers, 5 collection-centre operators, 5 service providers and 8 potential agents.
- Ask for transactions/week, current recording time/cost, dispute frequency, who pays for losses and what budget line can fund a service.
- Test fixed per-batch, monthly subscription and hybrid price cards. Do not invent pricing.
- Build bottom-up TAM/SAM/SOM from reachable businesses, verified batch volumes and observed willingness to pay. Do not use all national fishers as paying users.
- Calculate unit economics from actual cost inputs.

### Priority E — geography
Candidate cluster types: inland aquaculture (Mymensingh/Jashore/Rajshahi), haor/river (Sunamganj/Kishoreganj), coastal (Khulna/Bagerhat/Patuakhali), remote/char (Bhola/Noakhali). These are candidate geographies, not confirmed partners. Select one cluster based on producers, buyers, collection point, service providers, connectivity and power.

## 10. Research ethics and evidence labels

Use informed consent; anonymize all notes; do not collect NID or unnecessary personal data. Interview producers independently from buyers on price and dispute topics.

Every statement should be labelled internally as one of:
- Official rule
- Official statistic
- Documented external evidence
- Prototype behavior
- Interview/survey evidence
- Working hypothesis
- Design proposal
- Simulation
- Unknown / to verify

Every statistic must include source, year, geography, sample, definition and method. Distinguish physical, quality and market loss. Never invent interviews, prices, partnerships, adoption, market share or outcomes.

## 11. Expected outputs from Claude

Please continue the research and return:
1. A source-checked research update with full citations, page/table numbers and limitations.
2. A competitor matrix with documented evidence and unknowns.
3. A one-cluster bottom-up market-sizing framework (do not fabricate missing inputs).
4. Interview guides and a field observation/lot-trace template.
5. A payer/pricing validation plan and unit-economics worksheet with clearly labelled assumptions.
6. A prioritized gap list mapped to the Aethermind rubric.
7. If requested, revised text for the existing seven-slide deck and a three-minute video script.

Keep output practical, concise enough to use, but show calculations and evidence. Ask the user only for actual field notes or decisions that cannot be inferred. Do not ask them to repeat project history.

## 12. Source links to begin with

- DoF fisheries statistics portal: https://fisheries.portal.gov.bd/pages/static-pages/6922e13e933eb65569e2b13e
- DoF sector overview: https://fisheries.portal.gov.bd/pages/static-pages/6922e0ee933eb65569e2936d
- Mandal et al. 2024 DOI: https://doi.org/10.1016/j.heliyon.2024.e35531
- Mandal et al. full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11336719/
- BBS ICT statistics portal: https://bbs.gov.bd/pages/static-pages/6922e012933eb65569e25543
- BBS ICT 2024–25 report PDF: https://file-dhaka.portal.gov.bd/uploads/138b245a-e0ce-455a-9fb4-db7fc193a56e/689/842/183/689842183e1db807478886.pdf
- FOAB E-Traceability: https://foabbd.org/e-traceability
- DAM daily market price portal: https://market.dam.gov.bd/
- FAO fish post-harvest loss assessment guide: https://www.fao.org/3/i3084e/i3084e.pdf
- BIGD: https://bigd.bracu.ac.bd/

---

## Start here — instruction to Claude

Read the master handoff, official rulebook, current deck and demo. Then audit the research report against the original sources, starting with the DoF 2024–25 yearbook and the two newer PHL studies. Do not merely rewrite the report: close the evidence gaps, test the competitor claims, and build practical instruments that allow the user to collect primary evidence. Preserve the distinctions between documented facts, prototype behavior, hypotheses and proposals.
