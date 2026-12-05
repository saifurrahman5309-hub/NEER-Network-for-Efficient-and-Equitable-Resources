# NEER — Project Handoff & Continuation Brief

**Team:** HIGH_LATENCY  
**Project name:** NEER (নীর)  
**Project scope:** Bangladesh-focused fisheries supply-chain coordination, transaction accountability and post-harvest loss prevention  
**Purpose of this file:** Give a teammate or another AI model enough context to continue product, research, prototype, deployment, pitch and video work without relying on the original chat history.

---

## 1. Executive summary

NEER is an **assisted-access fisheries supply-chain management platform** designed for Bangladesh. It aims to create a continuous, batch-level digital record of fish as it moves from fishers/farmers through collectors, traders, wholesalers and buyers.

The platform focuses on five connected capabilities:

1. **Batch management:** register a catch/harvest batch, give it a unique identity and maintain its records.
2. **Supply-chain traceability:** link important handovers to the same batch, including parent-child relationships when a batch is split.
3. **Accountability:** record dispatch and receipt quantities, confirmations, discrepancies, prices and relevant costs.
4. **Batch Rescue:** coordinate requests for ice, cold storage or transport when a batch faces an operational problem.
5. **Loss Intelligence:** distinguish and analyse physical loss, quality downgrade/rejection and value/market loss at different supply-chain stages.

The Community Agent Network is an **accessibility mechanism**, not the whole product. It helps fishers who do not use smartphones or digital platforms comfortably access the same NEER workflows. Digitally capable participants should be able to use the platform directly.

NEER should not be presented as merely another fish marketplace, QR tracker, agent service, or chatbot. Its intended value is the connected loop:

**Batch record → custody/handovers → quantity and financial accountability → risk/issue reporting → service coordination → measurable loss information.**

The product is intended to keep basic access free for fishers. Long-term sustainability is expected to come from business customers and/or institutional partnerships, subject to market validation.

## 2. Problem framing: what NEER is trying to solve

The problem is not only that fish can spoil. Fish can also lose value through handling delays, inadequate icing/storage, transport constraints, quality deterioration, quantity discrepancies, rejected/downgraded product, opaque deductions and fragmented records.

At different stages, information may be kept in notebooks, phone calls, separate receipts or informal communications. When the sender's dispatch quantity differs from the receiver's recorded quantity, it can be difficult to establish what happened and where. Lack of a shared record also makes it harder to distinguish:

- physical fish loss;
- quality deterioration or downgrade;
- rejected quantity;
- dispatch-versus-receipt discrepancy;
- lower selling price or other market/value loss;
- legitimate service costs and commissions;
- unexplained deductions or disputed transactions.

**Do not claim that every intermediary is harmful.** Collectors, beparis, paikers, aratdars, transporters and service providers can perform useful aggregation, logistics, financing, holding and market-access functions. NEER's position is to reduce avoidable information gaps, undocumented transactions, preventable losses and disputes—not to eliminate every intermediary or promise a higher price in every transaction.

### Research statistic used in the latest video draft

A 2026 study of the small-scale fish value chain in **northeast Bangladesh** reported post-harvest loss estimates of approximately:

- **10.21% at farmer level**
- **12.31% at trader level**

The study's loss concept includes physical, quality and market/value loss; these percentages must **not** be described as the amount of fish that physically rotted. The findings are study-area estimates, **not national averages for all Bangladesh fisheries**. The study included 65 farmers and 95 traders/sellers (confirm exact group terminology against the paper before putting sample sizes on a slide).

Source: Islam et al. (2026), *Food Science & Nutrition*, DOI: https://doi.org/10.1002/fsn3.71809

When using the figures in a pitch/video, say that the study was conducted in northeast Bangladesh and that it measured post-harvest loss, including quality and market/value effects. Do not generalise to the whole country.

Other useful research/sector sources to investigate or cite:

- Department of Fisheries Bangladesh: https://fisheries.gov.bd/
- WorldFish: https://www.worldfishcenter.org/
- FAO: https://www.fao.org/
- FOAB E-Traceability: https://foabbd.org/e-traceability
- Bangladesh Telecommunication Regulatory Commission: https://www.btrc.gov.bd/
- World Bank Bangladesh: https://www.worldbank.org/en/country/bangladesh

Research must clearly identify publication year, study area, sample size, population and loss definition. Do not present old prices as current prices or local-study findings as nationwide statistics.

## 3. Product positioning and value proposition

**Recommended positioning:**

> NEER is an assisted-access fisheries transaction and post-harvest loss-prevention network that connects fish producers, supply-chain businesses and service providers through batch records, handover accountability, issue coordination and loss intelligence.

**Core promise:** make the journey and handling of each fish batch more transparent and accountable, while helping users identify where losses and discrepancies occur.

Potential user outcomes:

- Fishers can retain a record of catch/harvest quantity and transaction details.
- Collectors and buyers can confirm dispatch and received quantities.
- Discrepancies can be recorded with explanations rather than being automatically labelled theft or spoilage.
- Business participants can view batch journey and relevant price/cost records.
- Users can request help for ice, storage or transport issues through registered providers.
- Administrators can analyse recorded loss and operational issues by stage.

Avoid guarantees such as “eliminates post-harvest loss,” “guarantees fair prices,” “detects spoilage automatically,” or “removes middlemen.” NEER is intended to support better decisions and accountability; measurable impact needs field validation.

## 4. Core platform workflows

### 4.1 Batch Management

- Register a catch/harvest batch.
- Record species, quantity/weight, date/time, location, producer and other necessary operational details.
- Generate a unique batch identifier and QR reference.
- Maintain batch details and history.
- Support batch split into child/sub-batches while retaining parent-child lineage.
- Avoid putting personal identity data in a QR code; QR should resolve to a batch reference and access-controlled details.

### 4.2 Supply-chain journey and handovers

- Record sender, receiver, time, dispatch quantity and received quantity at key handovers.
- Sender and receiver should each confirm their relevant information.
- Record price and relevant deductions/costs where appropriate.
- Preserve a history of changes; confirmed records must not be silently overwritten.
- Batch journey should make it easy to follow the batch from producer to buyer.

### 4.3 Quantity reconciliation and transaction accountability

Example used in the pitch: 100 kg dispatched; 95 kg received. NEER flags a 5 kg discrepancy and allows the participants to record an explanation.

Important: a discrepancy is not proof of theft, spoilage or physical loss. Keep distinct fields for:

- dispatched quantity;
- received quantity;
- discrepancy;
- explanation/reason;
- rejected quantity;
- downgraded quantity;
- confirmed physical loss;
- sale price and relevant costs.

### 4.4 Batch Rescue

Purpose: coordinate support when a batch faces an operational problem such as insufficient ice, lack of cold storage or transport delay.

Proposed workflow:

1. An authorised participant reports an issue against a batch.
2. The issue type, location, requirement, urgency and required-by time are recorded.
3. NEER shows relevant registered providers (ice supplier, cold-storage operator, transport provider).
4. A provider manually confirms whether they can respond.
5. Request status progresses through Pending → Accepted → In Progress → Completed, or Rejected/Cancelled.
6. Resolution details, time and any cost can be recorded.

Boundaries:

- NEER coordinates requests; it does not own ice plants, cold rooms, trucks or staff.
- A provider listing is not proof of live availability.
- No guarantee of rescue if no provider is available.
- A handling issue is not a freshness test or food-safety certification.
- Start with a small locally verified provider network.

### 4.5 Loss Intelligence

Dashboard/analytics should separately show:

- confirmed physical loss;
- quality downgrade;
- rejected quantity;
- quantity discrepancies;
- market/value loss;
- estimated financial effect;
- stage/location/species or route patterns, where there is enough reliable data.

Do not combine these categories into one misleading “spoilage” number. Use transparent, traceable calculations and label estimated values appropriately.

### 4.6 Community Agent Network — accessibility layer

The agent is a neutral service facilitator, not automatically a buyer, collector or trader.

The agent may:

- help register a fisher/farmer;
- register catch/harvest information on the fisher's behalf;
- read back or explain details in Bangla;
- obtain the fisher's confirmation or record a dispute/correction;
- produce or provide a receipt;
- help the fisher access batch and rescue services.

The fisher must understand what is recorded and retain a way to dispute/correct it. The agent must not silently alter confirmed entries. Use independent agent accounts, audit history and role permissions. Agent commissions should reward completed, verified service—not mere batch creation, which could encourage fake/duplicate entries.

Use wording such as:

> “যেসব জেলে স্মার্টফোন বা ডিজিটাল প্ল্যাটফর্ম ব্যবহারে অভ্যস্ত নন, তাঁদের জন্য রয়েছে কমিউনিটি এজেন্ট নেটওয়ার্ক। এজেন্ট তাঁদের হয়ে তথ্য নথিভুক্ত করবেন, প্রতিটি তথ্য বুঝিয়ে বলবেন এবং সম্মতি নিয়ে রেকর্ড নিশ্চিত করবেন। ফলে নিজেরা স্মার্টফোন ব্যবহার না করেও জেলেরা নীরের ডিজিটাল সেবা নিতে পারবেন।”

### 4.7 Remote assisted-access booth — targeted, future option

The booth is not the core product and should not dominate the pitch. It is a possible backup access channel for selected remote areas where a local agent is unavailable and a booth is justified by research.

Proposed concept:

- Small assisted-access point with display, microphone and speaker; video camera optional.
- Presence sensor may wake the display, but must not automatically open a call or activate recording without user action/consent.
- User intentionally requests assistance; remote NEER agent answers through call-centre connection.
- Voice-first interface is preferable to video by default, for bandwidth and cost reasons.
- A connectivity/power survey is required before choosing broadband, mobile data, solar/battery or satellite connectivity.
- Consider digital weighing-scale integration or temperature logging only after a feasibility assessment. Temperature is a handling indicator, not proof of fish freshness.

The booth should be positioned as a targeted future option, not a nationwide commitment or a feature already implemented.

## 5. User categories and roles

Core participant groups:

1. Fisher / capture fisher
2. Aquaculture farmer
3. Collector
4. Trader / bepari / paiker / aratdar (subtypes may vary by actual role)
5. Buyer / wholesaler / institutional buyer
6. Service provider:
   - ice supplier;
   - cold-storage operator;
   - transport provider/logistics business.
7. Community Agent
8. Admin / Operations Manager (internal role only)

One person may have multiple roles, but each role should have separate permissions and category approval. A person acting as a Community Agent is not automatically approved as a buyer/trader/service provider.

## 6. Trust, registration and verification

Use category-specific registration, not one generic form. Support both individual accounts and business/organisation accounts. A sole proprietor should not be forced to provide company incorporation documents where not applicable.

### Four verification layers

1. Identity: who is the person/representative?
2. Category eligibility: is the person eligible for the chosen participant role?
3. Credential/document review: are relevant documents authentic/current and applicable to the activity?
4. NEER account approval: what privileges can the account use?

### Suggested category-specific checks

- **Capture fisher:** NID where available; Government Fisher ID (FID) where applicable; location and contact; assisted/local verification pathway where appropriate. Do not make FID mandatory for every farmer or fisher.
- **Aquaculture farmer:** identity, farm location/details, farm registration or applicable permission depending on activity and law.
- **Collector/trader:** individual identity; trade licence where applicable; business and collection point details; entity registration only if the organisation type requires it.
- **Buyer/wholesaler:** owner/authorised representative identity; trade licence where applicable; business/entity details; authorisation for employees; relevant activity-specific permissions where applicable.
- **Service provider:** owner/representative identity, business details and service-specific evidence. Transport, cold-storage and ice-supply capabilities need separate review; a trade licence alone does not prove operational capacity.
- **Community Agent:** identity, contact, operating area, local reference, training and NEER approval. If operating as a business, applicable business documents may also be required.
- **Admin:** internal appointment/authorisation, strong authentication and restricted access; no public self-registration.

Track distinct statuses rather than one generic “Verified” badge:

- identity: Pending / Verified / Locally Verified / Rejected;
- business identity: Not Applicable / Pending / Verified / Rejected;
- professional credentials: Pending / Verified / Expired / Rejected;
- category eligibility: Pending / Approved / Rejected;
- account: Restricted / Active / Suspended.

Do not claim access to NID databases or government verification integrations unless formally authorised and actually connected. A demo status must be labelled as simulated/manual sample review. Protect identity documents; minimise collection, restrict access, obtain informed consent and define retention/deletion rules.

## 7. AI and automation strategy

NEER should not call every rule or calculation “AI.” Core reliability should not depend on paid AI APIs. Basic access should remain free for fishers.

### Suitable early features

- **Rule-based risk flags:** delayed handover, unresolved rescue request, missing confirmations, unusual quantity discrepancy or incomplete records. Explain why a flag appears.
- **Quantity anomaly checks:** deterministic comparison of dispatch/receipt values and validation of data consistency. Do not infer theft or spoilage.
- **Provider matching:** filter manually registered providers by service type, location and declared capacity; provider confirms availability.
- **Operational summaries:** report recorded quantities, discrepancies, loss categories and unresolved requests.
- **Bangla voice-assisted data entry (future):** speech-to-text can propose form fields; code validates the fields; agent/fisher reviews and confirms before saving. This is planned, not to be claimed as a working prototype feature unless implemented and demonstrated.

Later possibilities, only when suitable real data exists:

- empirical post-harvest loss prediction;
- route/dispatch optimisation;
- other machine-learning models.

Do not claim automatic freshness recognition, disease diagnosis, food-safety certification or guaranteed spoilage prediction.

## 8. Business model and go-to-market hypotheses

The key unresolved business question is: **Will businesses pay because NEER reduces disputes, improves batch accountability, saves coordination time or provides useful operational records?** Validate this before claiming product-market fit.

### Potential payers

1. Wholesalers and institutional buyers that need batch records and quantity reconciliation.
2. Collection centres and processors that need batch management and operational reporting.
3. Development partners/NGOs/government programmes that may fund pilots or community access for measurable development outcomes.
4. Service providers that may pay for optional business tools if they receive measurable value.

### Potential revenue models to test

- business subscription;
- fee per completed, verified transaction/batch;
- optional advanced reports/analytics;
- partner-funded pilot deployment and agent training.

Basic registration and core access should remain free for fishers. Do not pass booth/agent costs directly to fishers in the initial model.

### Agent incentives

Prefer a fixed fee for a completed verified service rather than a percentage of fish sale value. Do not pay simply for creating a batch. Commission amount and number of daily transactions must be researched.

### Unit economics to calculate

- number of paying businesses;
- batches per business per month;
- subscription or transaction fee willingness-to-pay;
- verified transactions per agent per day;
- agent commission;
- staff, hosting, support and maintenance;
- booth equipment, connectivity, power and maintenance (only for locations considered);
- monthly revenue, operating cost, contribution margin and break-even.

Grants can fund pilots and early deployment, but should not be presented as the only permanent revenue source.

## 9. Market research plan

Use secondary research and primary field validation. Do not rely only on desk research or AI-generated competitor summaries.

### Workstream A — Problem and post-harvest loss

Collect studies on physical loss, quality degradation, market/value loss, icing, storage, waiting times, transport and handling. For each statistic record study year, location, sample size, definition and whether it is national or local.

### Workstream B — Supply-chain mapping

Interview fishers, farmers, collectors, traders, aratdars, wholesalers, retailers and service providers. Map purchase/sale price, quantity, time, commission, transport/storage/ice cost, deductions, rejected quantity and losses at each stage.

### Workstream C — Agent feasibility

Research agent recruitment, trust, training, workload, location, daily verified transactions, commission and dispute handling. Do not assume bKash agents will automatically become NEER agents.

### Workstream D — Booth feasibility

Identify actual locations with no nearby agent and test local connectivity, electricity, expected usage, safety, site permission, equipment and support costs. Compare agent-only versus broadband booth versus solar/remote-connected booth. Deploy only when the access benefit justifies costs.

### Workstream E — Competitors and substitutes

Study both digital competitors and offline alternatives. Use “Documented”, “Not documented” and “Not verified”; absence of public documentation does not prove a competitor lacks a feature.

### Workstream F — Willingness to pay and economics

Interview buyers, wholesalers, collection centres and processors. Ask what costly problem NEER solves, how they solve it today, whether they would pay, who approves spending and what price range is acceptable. Do not invent prices.

### Workstream G — Impact measurement

Track physical loss, downgrade, rejected quantity, discrepancy, price/value loss, response time, rescue resolution, net sale value per kg, agent productivity and cost per transaction. Keep metrics distinct and define each calculation.

### Suggested pilot design (proposal, not a proven commitment)

- One landing/collection cluster.
- Three to five community agents.
- Approximately 20–30 fishers/farmers as an initial research cohort, if feasible.
- 30 days of operation.
- Include several collectors/traders, buyers and a small verified provider network.
- Compare baseline and pilot records; measure completion rate, disputes, discrepancies, response time, operating cost and willingness to pay.

These numbers are proposed pilot parameters, not research findings or guaranteed results.

## 10. Competitor landscape and differentiation

### FOAB E-Traceability

Important overlapping initiative, especially for shrimp/prawn traceability. Its public materials describe farm/batch records, QR identification and supply-chain traceability. NEER must not claim to be Bangladesh's first fisheries traceability platform. Study current FOAB functionality, actual deployment/adoption, geographic coverage and user groups carefully.

Official page: https://foabbd.org/e-traceability

### BongoAgro

Research-based fisheries platform concept with digital/IoT-oriented features such as market information, monitoring and post-harvest support. Verify its current deployment and actual capabilities before comparisons.

### Macher Gari / Maach Gari

WorldFish/USAID-supported fish transport coordination initiative; relevant to the logistics portion of NEER. Confirm current operational status and project period before describing it as active.

### Digital MachHaat

WorldFish marketplace-related initiative. Relevant as a market-access comparison.

### Potential NEER differentiation to validate

- Community-agent-assisted access alongside direct platform access.
- Producer/sender and receiver confirmations.
- Batch lineage, including split-batch parent-child records.
- Dispatch-versus-received quantity reconciliation.
- Separate measurement of quantity discrepancy, physical loss, quality downgrade and market/value loss.
- Batch-linked requests for ice, cold storage and transport.
- Financial records across the batch journey.

These are potential differentiators, not proof of uniqueness. Confirm against each competitor's live functionality and deployment.

## 11. Prototype and current implementation status

### Existing demo

Known demonstration file: **NEER-Intelligence-Demo.html** (standalone HTML/CSS/vanilla JavaScript frontend). It is a demonstration, not a production system or a real multi-user backend.

The earlier prototype included or was being developed to include:

- dashboards and role navigation;
- catch/batch registration;
- batch journey and handovers;
- batch splitting;
- buyer receipt;
- Batch Rescue requests;
- Community Agent registration and agent workflows;
- Trust & Verification for individual and business accounts;
- organisation/member role permissions;
- admin review screens;
- simulated analytics and demo data.

Data is partly stored in browser localStorage. Some agent data is stored separately from the main demo database. Role switching is a demo selector, not real authentication or production authorisation.

### Previously identified issues to re-check in the current file

1. Service Provider access logic reportedly checked only the “Ice Supplier” subtype in one protection check, potentially blocking other approved provider types such as cold storage or transport.
2. Approval/eligibility logic did not consistently enforce review status of every mandatory document.
3. Community Agent approval needed explicit review of local reference/operating area in addition to identity and training.
4. QR code generation was not found in the earlier HTML inspection; the displayed QR may have been illustrative, not scannable. Confirm whether this has since been fixed.
5. Role switching is only frontend demonstration logic, not secure authentication or backend role enforcement.
6. Separate localStorage for core data and Agent Network can cause inconsistent status synchronisation.
7. Organisation subtype/individual-vs-organisation validation and employee permissions need end-to-end testing.
8. Do not represent document placeholders as actual uploads or government-verified documents.

All of these should be checked against the latest copy before assuming they remain unresolved.

### Current implementation truthfulness

The prototype must label simulated data and simulated review states. Do not claim actual government verification, live provider availability, real call-centre integration, installed booths, connected sensors, live GPS, or real AI voice transcription unless these have actually been implemented and tested.

## 12. Deployment and development workflow

### Current hosting situation

A NEER preview/site was previously published through Netlify. The user's Netlify dashboard showed **out of credits**, with production publishing and Agent Runners paused; the existing published site appeared to remain accessible. The project was marked private in one preview view, so public access must be tested in an incognito browser.

To share with judges:

- Make the live project public if Netlify offers the “Make public” action.
- Copy the actual public website URL (typically `https://<site-name>.netlify.app`).
- Do not submit the Netlify dashboard URL (`app.netlify.com/...`).
- Test without signing in, in an incognito window and on mobile.

### Recommended development workflow

- Use Codex on the local project for code changes, debugging and tests.
- Keep the source in GitHub; make commits/checkpoints before major modifications.
- Keep the original demo file backed up.
- Because Netlify deploys are credit-limited, consider Cloudflare Pages connected to GitHub for static hosting. This is a recommendation, not a completed deployment.
- For a plain static HTML project, common Cloudflare Pages settings are: no framework preset, no build command, output directory `.` (or the prepared public folder if one is used). Confirm repository structure before setting this.
- Do not invent or claim a new URL until a deployment is completed and verified.

## 13. Pitch deck requirements

- Maximum 7 pages.
- Team name: **HIGH_LATENCY**.
- Do not mention university, department or subject name.
- The deck should be problem-led and evidence-based, not merely a feature overview.
- Distinguish documented evidence from assumptions and proposed pilot targets.
- Cover Bangladesh fisheries context, problem and consequences, supply-chain actors, NEER workflow, competitor landscape, business model, pilot/feasibility, technical plan and SDG contribution.
- Primary SDG: **SDG 12, Target 12.3**.
- Supporting targets: **SDG 2, Target 2.3** and **SDG 8, Target 8.3**.

## 14. Three-minute video structure and latest decisions

Required timeline:

| Time | Section | Purpose |
|---|---|---|
| 0:00–0:30 | Introduction | HIGH_LATENCY, NEER and Bangladesh problem evidence |
| 0:30–2:25 | How It Works & Tech | Main platform workflow; community agents are supporting access, not the central product |
| 2:25–2:45 | UN Goal | SDG 12.3 primary; 2.3 and 8.3 supporting |
| 2:45–3:00 | Future Plan | Platform pilot, business validation, partner onboarding and geographic expansion; do not centre agents here |

### Key video narrative decision

The video must make NEER look like a fisheries supply-chain platform first. The main story is:

**Batch registration → batch journey/traceability → handover and quantity accountability → financial records → Batch Rescue → Loss Intelligence.**

Community Agent should be briefly explained as an alternative access path for fishers who are not comfortable using smartphones/digital platforms. Do not spend most of the 1:55 section on agents.

### Current Bengali narration workflow

- Use ElevenLabs **Eleven v4** for Bengali speech generation.
- Use the same voice across all four audio clips.
- The user tested a voice named “Tanvir – Calm and Knowledgeable”; its Bangladeshi Bengali accent/pronunciation should be checked before final use.
- In the speech, pronounce the team name as **“হাই লেটেন্সি”**. Do not feed `HIGH_LATENCY` to TTS, or it may read “high underscore latency”. The on-screen title should still display `HIGH_LATENCY`.
- Use Bengali phonetic text for terms that TTS may misread: “নীর”, “কিউ আর কোড”, etc.
- Do not paste section headings, timestamps or stage directions into the TTS text box. Only paste the narration and ElevenLabs audio tags.
- Eleven v4 supports expressive audio tags such as `[serious]`, `[thoughtful]`, `[confident]`, `[warm]`, `[short pause]`. Use sparingly; they guide delivery but do not guarantee exact timing or performance.
- Avoid forced laughter in this serious pitch; natural warmth and emphasis are better.

### Audio timing status (latest known)

- **AUDIO 01:** First draft generated at 42 seconds and exceeded the 30-second limit. A shortened version was provided afterward; the user has not yet reported its actual generated duration.
- **AUDIO 02:** An earlier concise version generated at 1:32. A longer version reached 2:20 and exceeded the 1:50 limit. A further shortened version was then provided with a target of 1:40–1:50; the user has not reported the actual duration of that final version.
- **AUDIO 03:** A shortened SDG narration was provided, target 20 seconds. Actual generated duration not confirmed.
- **AUDIO 04:** A shortened future-plan narration was provided, target 15 seconds. Actual generated duration not confirmed.

Do not assume the clips fit their allotted times until the user confirms actual generated durations. If a clip is too long, shorten wording first; only modestly adjust TTS speed. Do not make the voice unnaturally fast. The total should not exceed 3:00.

### TTS factual/content checks

- The northeast Bangladesh 2026 study statistic must be contextualised; do not call it a national average or pure physical spoilage.
- Say “ক্ষতি” with the correct scope (physical, quality and market/value effects) rather than implying all loss is rotting.
- The project name is pronounced “নীর”.
- The team name is spoken “হাই লেটেন্সি”.
- The 30-day pilot, one landing/collection cluster and business willingness-to-pay are proposed validation plans, not completed results.
- Future expansion: add collection centres, traders/wholesalers, institutional buyers and service providers, then expand geographically if the pilot validates the model.

## 15. Suggested continuation tasks for the next AI / teammate

Start by asking the team for the **latest actual NEER HTML file**, the current public website URL (if available), the latest 7-page PDF and the actual ElevenLabs audio durations. Do not assume earlier files or deployments are the newest.

Then work in this order:

1. Audit the latest frontend against the core workflows and previously identified bugs.
2. Confirm what is genuinely clickable/working versus simulated.
3. Confirm public demo accessibility; if Netlify publishing remains unavailable, deploy through GitHub + Cloudflare Pages or another available static host.
4. Finish the Bengali narration timing by using the actual generated durations for all four sections.
5. Finalise the 7-page deck and 3-minute video storyboard so the research claims, product scope and prototype status are consistent.
6. Build a small field-research plan with interview questions for fishers, collectors, buyers, service providers and potential paying businesses.
7. Validate the commercial payer, agent unit economics and whether any remote booth is actually justified.

## 16. Non-negotiable accuracy rules

- Never claim the platform is production-ready if it is still a frontend prototype.
- Never claim that government verification is connected unless authorised and implemented.
- Never claim live provider availability unless real availability data is integrated.
- Never claim a real call centre, physical booth, sensor network or AI voice-entry feature exists unless it is operating and demonstrated.
- Never say all middlemen are harmful or promise their elimination.
- Never call every quantity discrepancy physical loss, theft or spoilage.
- Never represent a local study as a nationwide estimate.
- Never invent market size, revenue, pricing, partner commitments, pilot results or adoption numbers.
- Keep core fishers' access free in the proposed model; identify business and institutional payers as hypotheses until validated.
- Preserve the project's integrated fisheries supply-chain identity. Agents and booths support access; they are not the product itself.

---

**End of handoff brief.**
