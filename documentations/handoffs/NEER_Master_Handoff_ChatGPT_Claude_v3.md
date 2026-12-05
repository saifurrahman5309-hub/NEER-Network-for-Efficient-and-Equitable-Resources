# NEER — Master Project Context & Research Handoff (v3)
**For shared use in ChatGPT and Claude**  
**Project team:** HIGH_LATENCY  
**Context updated:** 3 December 2026

**Purpose:** This master handoff consolidates the two MHTML conversation exports, the official Aethermind 2026 rulebook, the current seven-page NEER pitch deck, the latest NEER HTML demonstration, and the interim `NEER_Aethermind_Handoff.md`. It is intended to let another AI assistant continue the project without asking the user to restate its history, decisions, product scope, research questions or competition constraints.

**Current source files:**
1. `Comparing two options for hackathon - Claude.mhtml` — project-choice discussion, problem framing, agent/booth/USSD proposals, and competition strategy.
2. `brac hackathon (5).mhtml` — ChatGPT discussion of NEER, inclusion, agent-assisted access, registration/verification and research.
3. `Aethermind 2026 Official Rulebook.pdf` — authoritative competition rules, dates, requirements and scoring.
4. `NEER_HIGH_LATENCY_Pitch_Deck.pdf` — current seven-page deck submitted/prepared by HIGH_LATENCY.
5. `NEER-Intelligence-Demo.html` — latest supplied interactive frontend demonstration.
6. `NEER_Aethermind_Handoff.md` — interim v2 context summary; useful but subordinate to the actual source files above.
7. This document — consolidated v3 handoff.

This is a working context brief. It distinguishes implemented demo behavior from simulated workflows, proposed features, research hypotheses and verified rules. It does not claim that every market assumption or impact estimate has been validated.

---

## 1. Instructions for the AI assistant using this brief

When helping with NEER:

- Treat NEER as the current project. The earlier proposal/prototype is also referred to as **CatchCare** in the Claude conversation. Treat that as the earlier project name/context, not as a separate competing project.
- Do not recommend switching to PakaKotha. The teammate said the group leader had already submitted the fisheries project; Claude advised staying with the submitted project unless the submission could still be changed.
- Do not assume that all fishers can read, type, own smartphones or use websites.
- Keep the **independent NEER agent** separate from fish buyers, collectors and traders. The agent is a service-access intermediary, not automatically a buyer or broker.
- Do not claim all middlemen are harmful. Distinguish useful services (aggregation, transport, storage, market access, credit, weighing and market facilitation) from avoidable costs, opaque deductions, information asymmetry and unfair practices.
- Do not claim NEER will automatically reduce consumer fish prices or increase farmer income. Identify measurable outcomes and validate them.
- Do not present grants or NGO support as the permanent business model. Separate pilot/deployment funding from recurring commercial revenue.
- Do not claim a real NEER USSD short code, government integration, national agent coverage, live booth network, or functioning sensor hardware unless these have actually been implemented and verified.
- For prototypes, clearly mark simulated features and sample data as simulated.
- Distinguish **documented evidence**, **interview findings**, **working hypotheses**, **design proposals**, and **unvalidated assumptions**.
- Do not fabricate market figures, competitor features, user willingness to pay, partner commitments, regulatory requirements or connectivity coverage.
- When research is requested, prioritize Bangladesh-specific government, academic, FAO, WorldFish, World Bank, BTRC and BBS sources. Give study year, location, sample, method and limitations for every statistic.
- Keep the product focused. Prioritize one complete, reliable batch journey over implementing every proposed feature at once.

---

## 2. Project identity and purpose

**Project:** NEER (নীর)  
**Earlier name used in source discussion:** CatchCare  
**Core domain:** Bangladesh fisheries supply chain, transaction accountability and post-harvest loss prevention.

### Working positioning

NEER is an **assisted-access fisheries transaction and loss-prevention network** connecting fishers/farmers, independent community agents, collectors, traders, service providers and buyers through recorded batch information, transaction confirmations, quantity reconciliation and post-harvest support coordination.

NEER should not be positioned merely as a fish-tracking app or a generic marketplace.

### The problems NEER is intended to investigate and address

- Physical post-harvest fish loss and quality deterioration.
- Insufficient icing, cold storage and suitable transport.
- Delays between harvest, collection, transport and sale.
- Inconsistent or disputed weights between dispatch and receipt.
- Poorly documented prices, commissions, deductions and transaction costs.
- Limited access to reliable market and service information.
- Communication and coordination gaps among fisheries value-chain participants.
- Limited digital access for fishers/farmers with low digital literacy, feature phones or no personal smartphone.
- Difficulty accessing assisted digital services in remote locations.

The research must establish which of these problems are most important in each target segment and location. Do not assume they all have equal importance.

---

## 3. Stakeholders and role separation

The intended participant groups are:

| Participant | Role in NEER |
|---|---|
| Fisher / farmer | Produces or catches fish; needs accessible records and transaction confirmation |
| NEER community agent | Independently assists with registration, transaction records and access to NEER services |
| Collector / trader | Purchases, aggregates, handles and/or transports fish |
| Service provider | Provides ice, cold storage, transport or logistics |
| Buyer / wholesaler | Purchases fish and confirms received quantity, price and discrepancies |
| NEER operations/admin | Verifies accounts, manages permissions, monitors disputes and operates the platform |
| Institutional partner | May support pilot funding, agent recruitment, training, access points or implementation |

**Critical distinction:** A NEER agent is not automatically a buyer, collector or trader. The bKash analogy is about an independent local service point that helps people access a digital service and may earn a commission. Buyers and merchants remain separate participants.

---

## 4. Core NEER workflow

The most important journey to demonstrate and validate is:

1. A fisher/farmer visits a NEER agent or assisted-access point.
2. The agent registers/selects the participant with consent.
3. The agent records species, quantity/weight, harvest date/time, location and agreed price where relevant.
4. NEER creates a unique batch reference and QR code.
5. The agent reads the recorded details aloud in Bangla or presents them in an accessible way.
6. The fisher confirms, disputes or requests correction of the record.
7. The collector/trader records receipt and any quantity discrepancy.
8. The buyer confirms received quantity, purchase price, rejected/downgraded quantity and relevant deductions.
9. NEER maintains an auditable batch journey and calculates recorded quantity differences and outcomes.
10. If there is an operational issue (ice, storage, transport, delay), a participant or authorized agent can initiate a Batch Rescue request.
11. The platform records the final outcome for loss analytics.

### Trust and accountability requirements

- Separate agent, trader and buyer identities/accounts.
- Farmer confirmation of recorded weight and price.
- Buyer confirmation of received weight.
- Agents must not silently alter confirmed records.
- Corrections and disputes need an audit trail.
- Provide a printed receipt, voice readback, or SMS where available; do not assume the farmer owns a smartphone.
- The QR code should contain only a safe batch reference, not private personal information.
- Do not pay agents merely for creating batch entries; incentives should be tied to completed, verified activity to reduce fake or duplicate records.

---

## 5. NEER community agent model

### Purpose

Make NEER usable by fishers/farmers who may have low literacy, low digital literacy, feature phones or no personal smartphone.

### Potential agent profiles

- Independent local entrepreneurs.
- Existing mobile financial service agents/service-point operators.
- Local digital service providers.
- Cooperative representatives.
- Collection-centre support staff.
- Other trusted community representatives.

Fisheries-sector workers may be recruited, but an agent should not automatically be the buyer or trader for the same transaction. Test the conflict-of-interest risk carefully.

### Agent responsibilities

- Register fishers/farmers with consent.
- Register catch/harvest batches.
- Record species, weight, date and location.
- Read details back to the farmer in Bangla.
- Record confirmation or dispute.
- Generate batch reference/receipt.
- Help report handling problems and request Batch Rescue.
- Assist with handovers and access to prior records.

### Agent recruitment and operations questions to validate

- Who is willing and suitable to become an agent?
- Where should agents be located?
- How many fishers and batches can one agent serve?
- How long does each registration/confirmation take?
- What training is required?
- What commission makes the work worthwhile?
- Who funds the commission?
- What safeguards prevent fake entries, collusion or manipulation?
- What happens when an agent is absent?
- Can one remote agent serve multiple access points?
- Would an existing bKash agent or local service-point owner actually agree to add NEER services? Do not assume so without testing.

### Agent compensation

The preferred working hypothesis is a **fixed fee for a completed, verified service**, rather than a percentage of fish sale value. This is easier to budget and may reduce incentives to manipulate the recorded sale price.

The amount and payer are not yet validated.

Possible structures to test:
- Fixed commission per completed, verified batch/transaction.
- Monthly service-point retainer.
- Hybrid payment.

Agent remuneration should not reward raw batch creation alone.

---

## 6. Assisted-access booth model

The booth idea should be retained as a **targeted remote-access option**, not installed everywhere.

Use the name **NEER Assisted Access Point** rather than “sensor booth”.

The booth is intended to be placed at a maintained site beside a remote fishing/farming community, collection point or other suitable location — **not directly on a pond or river**.

### Three deployment tiers

#### Tier 1 — Physical NEER agent (default)
- Agent uses their own smartphone.
- Farmer receives in-person assistance.
- No dedicated booth/hardware.
- Suitable for established markets, collection centres and farming clusters.

#### Tier 2 — Local-connectivity booth
- Monitor, small computer, microphone, speaker; camera optional.
- Uses existing broadband or reliable mobile connectivity.
- Connects farmer to a remote NEER agent/call centre.
- Intended for locations with connectivity but no suitable physical agent.

#### Tier 3 — Remote-area booth
- Solar power and battery backup where grid power is unreliable/unavailable.
- Satellite internet (e.g. Starlink) only if service is available, lawful, technically suitable and economically justified at the specific site.
- Intended as a last resort for genuinely underserved areas.
- Needs maintenance, remote support staffing and security.

Do not assume all villages have broadband or that all remote sites need satellite connectivity. Audit the exact location.

### Proposed booth workflow

1. Farmer approaches the maintained access point.
2. Proximity sensor wakes the screen and plays a Bangla greeting.
3. Farmer voluntarily requests assistance using a simple control or speech.
4. The booth connects to a remote NEER agent/call centre.
5. Agent speaks Bangla with the farmer and accesses NEER.
6. Agent creates or updates the record.
7. Farmer hears the transaction details and confirms.

**Privacy/safety:** Presence detection should wake the display only. It must not automatically activate the microphone/camera or start transmitting audio. Connection must be voluntary and visibly indicated. Voice should be the default; video is optional.

### Potential sensors

The discussion identifies better-value sensors than presence detection:
- Digital weighing-scale integration to reduce manual weight-entry error.
- Temperature logging for storage/transport handling records.
- Booth power/connectivity health monitoring.

A temperature reading is only a handling indicator; it cannot independently certify freshness or food safety.

### Booth economics

Include:
- Equipment and installation.
- Electricity/solar/battery.
- Internet subscription.
- Maintenance/replacement.
- Cleaning/security/site arrangements.
- Remote-agent staffing and call-centre costs.
- Expected completed transactions per day/month.

Calculate each tier separately:

`Cost per completed transaction = Total monthly operating cost / Completed transactions`

A booth should only be deployed where it solves an access problem that a physical agent cannot solve as economically or reliably.

### Hackathon prototype

The booth should be represented through:
- A clearly labelled simulated booth screen.
- Simulated proximity detection.
- Bangla audio/greeting.
- Simulated remote-agent connection.
- A call-request workflow.
- Dummy connectivity/power readings if needed.

Do not manufacture a booth for the hackathon. The prototype should demonstrate the software interaction honestly.

---

## 7. USSD, IVR and feature-phone access

A future NEER USSD or IVR service could support feature-phone users.

Important constraints from the Claude discussion:
- Do not use bKash's shortcode or imply that NEER has access to it.
- A real NEER USSD shortcode requires an agreement with a mobile operator or authorized aggregator.
- A true IVR/telephony service also requires an operational provider and costs.
- A feature-phone menu can be simulated in the prototype and labelled “simulated”.
- Describe the future architecture as **USSD/IVR-ready**, not as an already operational service, unless a real operator integration exists.

The earlier Claude conversation mentioned a possible bKash short-code correction (`*247#` rather than `*246#`), but this should be independently verified before any external mention. It is not necessary to mention a bKash code in NEER's pitch.

---

## 8. Business model — unresolved questions and options

### Core principle

Basic registration and access for fishers/farmers should be free at the point of use.

The permanent business must not depend entirely on grants. Grants/NGO/government support can help fund initial pilots, agent recruitment/training, access points and deployment.

### Potential commercial payers

1. Wholesalers and institutional buyers.
2. Large collection centres and trading businesses.
3. Processors/exporters.
4. Service providers (ice, cold storage, transport) if NEER delivers measurable commercial value.

### Revenue models to test

| Model | Potential payer | Value offered |
|---|---|---|
| Fee per completed verified batch | Buyer/wholesaler/processor | Reliable batch and transaction records |
| Monthly subscription | Collection centre/trading business | Batch management, reconciliation and reporting |
| Service-provider subscription | Ice/storage/transport provider | Service management and qualified customer requests |
| Institutional service contract | NGO/development programme/public partner | Assisted access and measurable development outcomes |

### Critical business-model contradiction

NEER wants to reduce avoidable intermediary costs, but buyers/traders may be the paying customers. Judges may ask why NEER charges the very businesses it claims to improve the system around.

Answer only if supported: NEER is not trying to eliminate all intermediaries. It aims to reduce avoidable information gaps, undocumented transactions, unnecessary coordination costs and preventable losses while preserving useful services such as aggregation, transport, storage, market access and financing.

Do not promise lower consumer prices or higher farmer prices without evidence.

### Funding partners

BRAC, WorldFish, the Department of Fisheries, government fisheries initiatives and development organizations were suggested as potential partners. **No partnership or funding commitment is confirmed.** Investigate active programmes, eligibility, overlap, procurement and partnership requirements before naming any organization as a supporter.

### Unit economics to calculate

- Number of paying businesses.
- Monthly subscription or fee per verified batch.
- Batches per business.
- Agent commission.
- Agent transactions and net income.
- Cost per physical-agent transaction.
- Cost per broadband-booth transaction.
- Cost per solar/satellite-booth transaction.
- Call-centre and support cost.
- Equipment depreciation, internet and maintenance.
- Customer acquisition and training cost.
- Monthly fixed and variable costs.
- Break-even transaction volume.

Simplified calculations:

`Agent net income = Commission revenue – Agent operating costs`

`Booth cost per transaction = Total monthly booth cost / Completed booth transactions`

`Contribution per batch = Revenue per batch – Variable cost per batch`

`Break-even batches = Monthly fixed costs / Contribution per batch`

Do not insert arbitrary prices. Test willingness to pay and costs with real businesses and potential agents.

---

## 9. Market research and competitor context

### Core research areas

1. Post-harvest physical loss.
2. Quality deterioration/downgrading.
3. Market-related loss.
4. Price and commission structure.
5. The producer's share of final price.
6. Transport, ice and storage costs.
7. Weight discrepancies and transaction disputes.
8. Dadon/advance financing dependency.
9. Phone ownership, digital access and digital literacy.
10. Existing services and alternatives.
11. Business willingness to pay.
12. Agent and booth operating economics.

### Supply-chain actors to map

Fisher/farmer → local collector/bepari → rural paikar/aratdar → urban wholesaler/paikar → retailer/institutional buyer → consumer.

Actual chains vary by species, location and market.

Do not assume all intermediaries are harmful. Research the service each actor provides, the cost incurred, commissions, transport/storage, financing, margin and net value addition.

### Competitors and substitutes to investigate

- **FOAB E-Traceability:** The prior research discussion identifies an existing shrimp-farm/batch-traceability initiative with QR-based identification and supply-chain information exchange. Pilot areas mentioned were Dumuria, Khulna and Chakaria, Cox's Bazar. Investigate current scope and deployment; do not claim NEER is the first fisheries traceability platform.
- **BongoAgro:** Identified in the Claude discussion as a competitor/overlapping fisheries/agri-tech concept. Exact live functionality and deployment need verification.
- **Macher Gari:** Identified as a fish-transport coordination initiative; verify its current status and features.
- **Digital MachHaat:** Identified as a digital marketplace / fisheries initiative; investigate its actual operating model and reach.
- Offline substitutes: notebooks, manual receipts, phone calls, informal buyer networks and existing market/collection arrangements.

Use a feature matrix with columns such as batch traceability, assisted access, farmer confirmation, buyer confirmation, quantity reconciliation, price records, loss measurement, rescue coordination and remote access. Use “documented”, “not documented” and “not verified”; do not assume a competitor lacks a feature because it is not visible online.

---

## 10. Research methodology already proposed

The ChatGPT conversation proposed a mixed-methods, multi-stage research plan.

### Geographic research clusters

Candidate environments:
- Inland aquaculture: Mymensingh, Jashore or Rajshahi.
- Haor/river fisheries: Sunamganj or Kishoreganj.
- Coastal/estuarine fisheries: Khulna, Bagerhat or Patuakhali.
- Remote char communities: selected areas in Bhola or Noakhali.

These are candidate research settings, not confirmed deployment locations. Choose final sites after checking production data, local market density, connectivity, access and partner availability.

### Initial discovery interviews

Start with 25 interviews:
- 8 fishers/farmers.
- 4 collectors/traders.
- 3 buyers/wholesalers.
- 3 service providers.
- 4 potential agents.
- 3 fisheries/development-sector representatives.

Purpose: refine interview instruments and identify the most important issues before large-scale surveys.

### Expanded research targets (planning estimates, not actual completed research)

| Method | Suggested sample | Output |
|---|---:|---|
| Stakeholder interviews | 60–80 | Operational/behavioral insights |
| Structured survey | 400 respondents | Quantitative market validation |
| Transaction lot tracking | 30–40 lots | Supply-chain economics |
| Agent usability testing | 12–16 agents | Agent workflow feasibility |
| Booth prototype testing | 24–36 users | Accessibility/usability |
| Connectivity audits | 12 locations | Booth-tier suitability |
| Business pricing experiments | 40–60 commercial prospects, drawn from eligible business respondents | Willingness-to-pay evidence |
| Operational pilot | 3–4 locations | Real operating economics/outcomes |

A sample of 400 is not automatically nationally representative. A national estimate requires a proper sampling frame, probability selection, sample-size calculation, non-response adjustment and weighting.

### Fishers/farmers interview topics

- Species, production/catch volume and selling location.
- Who purchases fish and how many intermediaries are involved.
- Who weighs the fish and determines the price.
- How weights and prices are recorded and confirmed.
- Ice, storage and transport costs.
- Delays and quality deterioration.
- Weight disputes, deductions and rejected fish.
- Advance payments/loans and dadon arrangements.
- Phone type, phone ownership, internet access and digital-service use.
- Existing experience with local agents.
- Trust in an independent NEER agent.
- Preferred confirmation: voice readback, printed receipt, SMS or other method.
- Interest in a nearby assisted-access point/remote booth and barriers to use.

Interview farmers independently, not in the presence of a buyer/trader who could influence their answers.

### Trader/collector interview topics

- Number of suppliers and volumes.
- Purchase/dispatch/receipt recording practices.
- Weight discrepancies and disputes.
- Purchase/sale pricing.
- Transport, ice, storage, labour and market costs.
- Spoilage/downgrading.
- Administration time and current tools.
- Potential value of verified batch records.
- Willingness to pay and who would approve the purchase.

Ask to see an anonymized record of a recently completed transaction where possible.

### Agent interview topics

- Current services and customers.
- Existing phone/internet/device access.
- Willingness to offer NEER services.
- Time per batch registration.
- Training requirements.
- Commission preference and minimum acceptable earnings.
- Operating expenses.
- Conflicts of interest.
- Error/dispute handling.
- Agent absence/backup arrangements.
- Whether one remote agent could serve multiple booths.

### Buyer/wholesaler topics

- Supplier count and monthly volumes.
- Dispatched vs received quantity.
- Rejected/downgraded quantities.
- Dispute-resolution cost.
- Current traceability/record systems.
- Commercial value of verified batch records.
- Subscription vs per-batch pricing preference.
- Decision-maker and purchase approval process.
- Actual pilot commitment, not just verbal interest.

### Service provider topics

Interview ice, storage and transport businesses separately. Collect service capacity, utilization, seasonal demand, operating costs, booking practices, missed requests, customer acquisition, geographic coverage and interest in NEER's service-request management.

### Transaction-level lot tracking

Follow 30–40 fish lots from producer to final buyer. Record:
- Original weight and price.
- Each handover's received/dispatched weight.
- Purchase and selling prices.
- Commissions, fees and deductions.
- Transport, ice and storage costs.
- Time delays.
- Physical losses.
- Quality downgrading.
- Final sale/outcome.

Use consent and anonymized IDs.

### Distinguish loss categories

- Physical loss: fish spoiled/discarded; measure kg.
- Quality loss: fish sold at a lower grade; measure price impact.
- Market loss: sale below an appropriate comparable market value due to relevant market conditions; adjust for species, grade, location, timing and costs.

Do not treat purchase-to-sale price difference as intermediary profit. Subtract legitimate marketing, transport, storage, labour, financing and loss costs.

### Transaction diary

Ask selected farmers/traders to keep a 7–14 day transaction diary. Record date, species, quantity, buyer/seller, price/kg, weight changes, expenses, delays, losses and deductions. Researchers/agents can assist low-literacy participants.

---

## 11. Agent and booth prototype experiments

### Agent test

Recruit 12–16 prospective agents across the research locations. Ask them to:
1. Register a sample fisher.
2. Create a batch.
3. Enter species, quantity, date, location and price.
4. Read the information back to the fisher.
5. Record confirmation or dispute.
6. Generate a receipt.
7. Report a discrepancy.

Measure completion time, errors, training needed, assistance needed and user confidence.

Test fixed transaction commission, monthly retainer and hybrid compensation. Compare net earnings with actual time and costs.

### Booth test

Recruit 24–36 potential users, including participants with low literacy/digital skills and feature-phone access.

Compare:
1. Physical agent assistance.
2. Broadband booth with remote agent.
3. Remote booth under simulated weak-connectivity conditions.

Tasks:
- Request help.
- Register a batch.
- Report a handling problem.
- Confirm a transaction.

Measure task completion, time, errors, assistance needed, understanding, privacy concerns, preference and cost.

### Connectivity audits

At 12 candidate sites (three per cluster), measure:
- Mobile signal by available operator.
- Download/upload speed.
- Latency and packet loss.
- Dropouts at different hours.
- Electricity reliability.
- Solar feasibility/shading/space.
- Daily foot traffic.
- Distance to market, collection centre and agent.
- Security and privacy.
- Estimated transaction demand.

Perform tests during actual market operating hours. One speed test is insufficient.

---

## 12. Business-model validation

Test three principal revenue models:

1. Per completed verified batch — potential payer: buyer/wholesaler/processor.
2. Monthly business subscription — potential payer: collection centre/trading company.
3. Institutional service contract — potential payer: NGO/development programme/public partner for assisted access and measured outcomes.

Optional: commercial service-provider subscription if NEER demonstrably generates value for ice/storage/transport businesses.

### Willingness-to-pay methods

- Measure existing admin, communication, recordkeeping, dispute, missed-delivery and spoilage-related expenses.
- Test different pricing structures with comparable businesses; randomize package presentation.
- Record preferred price, chosen package, required features and rejection reasons.
- Seek paid trials, signed pilot participation letters or defined transaction commitments.

Do not treat a verbal “yes, I would pay” as proof of willingness to pay.

### Funding and partnership distinction

Grants/NGO/government support can fund initial pilots, agent recruitment/training and access points. They should not be treated as recurring commercial revenue.

Investigate BRAC, WorldFish, Department of Fisheries and other potential partners, but no commitment is confirmed. Check active programmes, eligibility, overlap and partnership requirements before naming them as supporters.

---

## 13. Pilot design and impact measurement

After research/prototype testing, proposed pilot:
- 10–12 weeks.
- 3–4 locations.
- Inland aquaculture, haor/river, coastal and potentially remote low-connectivity setting.
- Begin with physical agents; only deploy a real booth after site/cost validation.
- Collect baseline before deployment and repeat measures during/after the pilot.
- If possible, compare with similar non-NEER sites or use phased rollout.

### Metrics

**Agent:**
- Verified transactions.
- Average time per transaction.
- Farmer confirmation rate.
- Recording accuracy.
- Dispute frequency.
- Cost per transaction.
- Agent net earnings.

**Booth:**
- Daily usage.
- Successful call connections.
- Waiting time.
- Completed sessions.
- Uptime during scheduled hours.
- Cost per completed session.
- User satisfaction.

**Business:**
- Paying businesses.
- Recurring revenue.
- Retention.
- Batches processed.
- Admin time saved.
- Disputes.

**Fisheries impact:**
- Physical loss per 100 kg.
- Quality-downgraded quantity.
- Price received per kg.
- Producer share of final price.
- Quantity discrepancies.
- Rescue response/resolution.

Use baseline and follow-up comparisons. With a small pilot, report observed changes and limitations; do not claim definitive causation.

### Preliminary proposed pilot targets

These are suggested management targets to refine after baseline data, not established industry benchmarks:
- Agent-assisted record accuracy: ≥95%.
- Farmer confirmation of completed records: ≥90%.
- Successful booth assistance sessions: ≥80%.
- Booth uptime during scheduled hours: ≥95%.
- Unresolved discrepancies: declining over the pilot.
- Businesses willing to enter a paid pilot: 3–5.
- Basic fisher registration fee: zero.

---

## 14. Existing evidence and figures mentioned in the conversations

These figures were mentioned in the earlier ChatGPT research discussion. **Before using any externally, obtain and verify the full original citation, methods and definitions.** Do not combine them as though they are comparable.

| Source/period as described | Finding in the conversation | Important caveat |
|---|---|---|
| 2024 marine fisheries study | 0.82% physical loss; 6.41% market loss; approximately US$151m estimated annual loss within the study's marine-fisheries scope | Not all Bangladesh fisheries |
| 2025 marine fisher study | Estimated 17.75% total post-harvest loss | Confirm definitions and study population |
| 2026 small-scale fish value-chain study, Northeast Bangladesh | About 10% farmer-level and 12% trader-level loss | Study-area result, not national average |
| Same 2026 study | 53.85% of surveyed farmers and 74.74% of surveyed sellers reported lack of cold storage as a problem | Sample-specific; reported samples included 65 farmers, 95 sellers and 60 consumers |
| Same 2026 study | 47.69% of farmers and 96.84% of sellers recommended improved icing/storage | Sample-specific |
| 2023 fish value-chain study | 200 fish farmers and 212 market actors across three districts; describes roles/services of beparis, paikers, aratdars and retailers | Field data described as collected in 2018; do not use historical prices as current |
| DoF FY 2023–24 | 50.18 lakh MT total production; 59.34% inland culture, 28.13% inland capture, 12.53% marine capture | Verify yearbook table and exact labels |
| BBS ICT survey, Apr–Jun 2026 | 89.6% mobile use; 65.6% phone ownership; 59.2% internet use; 75.1% household smartphone access | National indicators, not fisher-specific |
| BTRC, Apr 2026 | 74.52% internet penetration; 8.48% fixed broadband; 66.05% mobile internet penetration | Subscription-based indicators; not site-level reliability |
| World Bank document, Aug 2025 | 58% of mobile connections were 4G or better; 1.4% fixed broadband penetration reported | Different definitions from BTRC metrics; do not compare directly without checking |

The 2026 figures and dates are particularly important to verify because they are time-sensitive and source details were not fully reproduced in the MHTML export.

---

## 15. Competitor and alternative landscape

| Initiative/alternative | What the conversations say | Required next step |
|---|---|---|
| FOAB E-Traceability | Shrimp-farm records, batch traceability, QR identification and supply-chain information exchange; pilot areas mentioned: Dumuria, Khulna and Chakaria, Cox's Bazar | Verify current functionality, scale, users and deployment |
| BongoAgro | Mentioned as an overlapping fisheries/agri-tech competitor | Verify product, features, activity and market |
| Macher Gari | Mentioned as fish-transport coordination initiative | Verify operating status and capability |
| Digital MachHaat | Mentioned as a digital fisheries marketplace initiative | Verify current model and reach |
| Offline notebooks/manual receipts | Existing substitute | Study costs, errors, accessibility and trust |
| Phone calls/informal buyer networks | Existing substitute | Study actual use and limitations |

NEER must not claim “first” in fisheries traceability without a thorough competitor review.

---

## 16. SDG alignment

- **Primary:** SDG 12, Target 12.3 — reduce food loss along production and supply chains, including post-harvest losses.
- **Supporting:** SDG 2, Target 2.3 — improve productivity and incomes of small-scale food producers, including fishers.
- **Supporting:** SDG 8, Target 8.3 — promote productive activities, entrepreneurship and growth of micro, small and medium-sized enterprises.

Treat these as intended contributions. Actual impact requires pilot measurement.

---

---

## 17. Project history and current decision

- The fisheries project was initially called **CatchCare** and is now **NEER (নীর)**.
- A separate proposal, **PakaKotha 2.0**, was discussed in the Claude conversation. PakaKotha was the user's separate concept; the team leader had already submitted the fisheries project for Aethermind, and the practical decision was to stay with NEER and strengthen it. Do not recommend switching projects unless the user explicitly reopens that decision.
- The Claude chat originally compared PakaKotha and CatchCare. Claude considered PakaKotha stronger in scripted AI/demo readiness but CatchCare/NEER stronger in fisheries problem evidence, SDG 12.3 alignment and Agriculture/Agritech fit.
- The user raised the concern that many fishers/farmers may have low literacy or low digital literacy, feature phones, shared phones, or no smartphone. The agreed response is assisted access, not assuming that every fisher will use a web app independently.
- The user proposed the independent agent model, then clarified that NEER agents are **not buyers**. The analogy is bKash agents as independent access/service points, not merchants who accept bKash payments.
- The user also proposed a hands-free remote-access booth at a maintained location beside (not on) a pond/river or remote community site. The booth would connect a farmer to a remote NEER agent/call centre. The concept is retained as a targeted, simulated/roadmap access tier, not a nationwide hardware commitment.
- The user suggested a NEER USSD service. A real shortcode requires a telecom operator or authorized aggregator integration; a feature-phone menu can be shown as a clearly labelled simulation.
- Current project team name: **HIGH_LATENCY**. The current pitch deck lists Md. Saifur Rahman, Md. Azraful Alam, Wasifur Rahman and Rafiul Alam. The interim handoff identifies Md. Saifur Rahman as team leader and says the fisheries project was already submitted by the team leader.
- Do not insert university or subject/department details into future pitch materials unless the user specifically requests them. The user previously asked that these not be included in the deck.

---

## 18. Official Aethermind 2026 rules — authoritative reference

**Source:** `Aethermind 2026 Official Rulebook.pdf` (18 pages). This section follows the uploaded official rulebook, not an informal summary. If another source conflicts with it, use the official rulebook or ask the organizers.

### 18.1 Competition theme and eligibility

- Official theme: **“AI and Software for Social Good with a Sustainable Business Model.”**
- Teams must use AI and software to build practical working products that solve real problems in Bangladesh and can sustain themselves as a business.
- Eligible participants: students currently enrolled in undergraduate programmes at recognized universities in Bangladesh. Masters, graduate and diploma students are not eligible.
- Team size: 2–4 undergraduate students.
- Each person may be on only one team.
- Multi-university teams are allowed.
- At least one team member must be studying STEM.
- Every team must nominate a team leader.
- After the Top 50 announcement on December 9, 2026, team membership cannot be changed.
- At least two registered team members must physically attend Demo Day at BRAC University; fewer than two means disqualification.

### 18.2 Competition categories and SDGs

The official categories are:
1. Agriculture (Agro / Agritech).
2. Medical and Healthcare.
3. Daily Goods (FMCG) and Retail.
4. Microfinance and Financial Inclusion.
5. Industry and Enterprise Automation.
6. Education (Edtech).

NEER's likely category is **Agriculture (Agro / Agritech), Section 2.1**. The rulebook's agriculture examples include B2B links between farmers and buyers, delivery tracking for fresh food, middlemen/lost-profit issues, small-farmer support and access to expertise. Fisheries is not explicitly named in the category text. The team should confirm with the organizers that fisheries supply-chain software is accepted under Agriculture/Agritech; do not state organizer confirmation unless received.

Every product must name at least one specific UN SDG target number and show clear proof of how it contributes.

NEER's proposed targets:
- **Primary: SDG 12, Target 12.3** — reduce food losses along production and supply chains, including post-harvest losses.
- **Supporting: SDG 2, Target 2.3** — improve productivity and incomes of small-scale food producers, including fishers.
- **Supporting: SDG 8, Target 8.3** — support productive activities, entrepreneurship and growth of MSMEs.

These are intended contributions. Actual impact requires baseline and pilot measurements.

### 18.3 Round 1 dates and required submissions

- Team registration deadline: **December 4, 2026**.
- Round 1 preliminary submission deadline: **December 5, 2026**.
- Round 1 judging and Top 50 announcement: **December 9, 2026**.
- Team registration and Round 1 preliminary submission are free.

All four submission links must be public:
1. **Lean Canvas / pitch deck:** Google Drive PDF, maximum 7 pages/slides, link access set to “Anyone with the link can view”. It must show the problem, how users use the product and the business model.
2. **Video pitch:** public or unlisted YouTube link, maximum 3 minutes.
3. **Code repository:** public GitHub repository created on or after November 25, 2026.
4. **Frontend mockup/prototype:** publicly accessible deployment (e.g. Vercel, Netlify, GitHub Pages) or public interactive Figma prototype.

### 18.4 Official 3-minute video time plan

- 0:00–0:30 — team name, product name and main problem.
- 0:30–2:25 — how the product works, architecture and technology.
- 2:25–2:45 — chosen SDG target and contribution.
- 2:45–3:00 — future launch and growth plan.

### 18.5 Round 1 judging rubric — 100%

| Criterion | Weight | What the official rulebook asks judges to evaluate |
|---|---:|---|
| Problem Statement & Solution Fit | 30% | Clear, urgent Bangladesh-specific problem; logical AI/software solution to root cause |
| Market Research & Target Audience | 25% | Validated market size, alternatives, real pain points and clear target customer with solid evidence |
| Business Model & Scalability | 20% | Clear revenue model, realistic unit economics and practical nationwide scaling path |
| Technical Feasibility & Frontend Mockup | 15% | Realistic system buildable in 10 days; deployed frontend demonstrates the core flow |
| UN SDG Alignment | 10% | Specific SDG target and measurable social/environmental indicators |

Market research plus business model together are **45% of Round 1**. These are the main areas where NEER needs stronger evidence and financial validation.

### 18.6 Round 2 finalist confirmation

- Top 50 announced December 9.
- Confirmation window: December 9, 2026, 12:00 PM to December 11, 2026, 11:59 AM.
- Maximum 40 teams proceed to the build phase; the first 40 selected teams to complete confirmation are accepted. The other 10 are waitlisted.
- Fees: 2-member team BDT 1,500; 3-member team BDT 2,000; 4-member team BDT 2,500.
- Payment is via direct bKash or bank transfer using details sent by organizers.
- Team must submit a valid bKash TrxID or bank reference, sender details and proof of payment.
- Invalid, duplicate or unverifiable payment reference causes disqualification.
- No refunds.
- Waitlisted teams may be invited if slots open; the rulebook specifies a 12-hour confirmation window for invited waitlisted teams.

### 18.7 Round 3 build phase and repository restrictions

- Build phase: **December 11, 2026, 12:00 PM through December 20, 2026, 11:59 PM**.
- The public GitHub repository must have been created on or after November 25, 2026.
- All backend, database and AI implementation must be written and committed during the 10-day build window.
- Every team member who writes code must commit from their own GitHub account.
- The team must have commits on at least 8 of the 10 build days.
- The official rulebook explicitly bans pre-built functional backend logic, database schemas, API integrations and AI/ML model implementations before December 11 at 12:00 PM. It also prohibits submitting an existing startup product, old project or bulk-uploading pre-written code during the build window.
- The static Round 1 frontend mockup / interactive wireframe created November 25–December 5 is exempt.
- Documentation can be in the repository. Keep the README updated with project overview, tech stack, prototype instructions and disclosures for AI tools, outside APIs and open-source libraries.
- Use an open-source licence such as MIT or Apache 2.0.
- Every registered member must participate in building the product.

### 18.8 Demo Day format and scoring

- Demo Day: **December 21, 2026**, BRAC University Multipurpose Hall, Merul Badda Campus.
- Team setup and final integration: 10:00 AM–12:30 PM.
- Code freeze: **2:00 PM sharp**. No further commits or code changes during judging.
- Judging: 2:00–5:00 PM, five parallel panels, eight teams per panel.
- Each team receives an exact 20-minute slot:
  - 8 minutes live product demo.
  - 5 minutes business model and market pitch.
  - 5 minutes Q&A.
  - 2 minutes transition.

**Demo Day rubric:**

| Criterion | Weight |
|---|---:|
| Working Product | 35% |
| Business Model, Scalability & Practicality | 30% |
| AI Integration | 15% |
| Real Problem & SDG Impact | 10% |
| Final Presentation | 10% |

Tie-break order: Working Product, then Business Model/Scalability/Practicality, then AI Integration.

### 18.9 AI, third-party tools and hardware guidance

Official rulebook Section 7.2:
- Any image or video created fully by AI must be clearly labelled or watermarked.
- If AI tools help write code, generate data or create audio, or if outside APIs/open-source tools are used, list them in `README.md`.
- A simple wrapper that sends a basic prompt to an outside AI API without the team's own logic, data processing or system work will score poorly.

Separate organizer FAQ pasted into the Claude conversation (not the same document as the official rulebook):
- AI-generated pitch videos, visuals and voiceovers are allowed if disclosed.
- README.md is sufficient documentation for Round 1.
- HTML/CSS/JS and interactive Figma prototypes are allowed.
- Pure hardware projects are not permitted.
- Sensor-based concepts should use simulated/dummy data wherever possible.

Treat the hardware statements as organizer FAQ guidance supplied in the conversation. The proposed booth should therefore be shown as a software simulator in the hackathon prototype, not as a fabricated hardware product.

---

## 19. Current submitted/prepared pitch deck — seven-page source review

**Source:** `NEER_HIGH_LATENCY_Pitch_Deck.pdf`, 7 pages. This is the current deck to use as the baseline unless the user supplies a newer version.

Team name: **HIGH_LATENCY**. Team names printed on the deck: Md. Saifur Rahman, Md. Azraful Alam, Wasifur Rahman and Rafiul Alam. Do not add university or subject/department details unless asked.

### Page-by-page content

1. **Project Introduction:** “Fish can lose value before it reaches the buyer.” NEER is described as a Bangladesh-focused fisheries coordination platform making batch journey, handoffs, quantity changes and support requests visible in one shared record. It describes assisted Bangla registration/read-back for producers, shared dispatch/receipt records for operators and better incoming-batch/support records for buyers and providers. It acknowledges that the prototype uses simulated data and field need/impact remain to be validated.
2. **Problem Evidence:** 5.018 million MT fish production in FY 2023–24; 6.41% market loss in a studied marine-fisheries sample; approximately US$151 million estimated annual marine-fisheries post-harvest loss; physical loss 0.82%; monetary loss US$228.52/tonne. These marine-fisheries loss figures are explicitly not national all-fisheries rates. The deck attributes them to Mandal et al., *Heliyon* 10(15), 2024, DOI `10.1016/j.heliyon.2024.e35531`, and the production figure to the Department of Fisheries Yearbook 2023–24.
3. **Problem Breakdown:** Maps failures across landing/harvest, collection, storage/movement, receiving, and sale/outcome. References Bangladesh Agricultural Research Council, *Fisheries Research in Bangladesh: Needs and Priorities* (2023), Table 28, p.82. The cited table marks research constraints across divisions; it does not prove local prevalence at a chosen pilot site.
4. **Solution / Product Workflow:** Five actions — Record, Confirm, Identify, Reconcile, Respond. Creates a batch ID and privacy-safe QR reference, confirms handoffs, compares dispatched/received quantities and links operational issues to Batch Rescue. Rescue request states: Pending, Accepted, In Progress, Completed. NEER coordinates but does not own or guarantee ice, cold storage or vehicles; provider availability is manually maintained and confirmed by providers.
5. **Users, Market Context and Differentiation:** “Operational layer — not another fish marketplace.” Users: fishers/farmers, daily operators, commercial buyers, support network, access partners. References FOAB E-Traceability, Maach Gari and BongoAgro as landscape items for further validation. The deck explicitly avoids claiming a freshness sensor, government certification, guaranteed cold chain, live GPS, payment network, or that every discrepancy proves theft/spoilage.
6. **Operating Model / Lean Canvas / Pilot:** Payer hypotheses are wholesale organizations, service providers or programme partners; no price or payer is validated. Proposed 30-day pilot: 3–5 agents, 20–30 fishers and a small group of collectors, buyers and providers. Measures: adoption, producer-confirmed batches, two-sided handoffs, weight variance/reasons, rescue response, rejected/downgraded/lost value and repeat use.
7. **Feasibility / Impact / Ask:** MVP capabilities, SDG 12.3 primary with 2.3 and 8.3 supporting. Technical guardrails: secure backend/database, role-based authorization, protected documents, consent/audit trail, offline/low-connectivity handling and manual review. Ask: a fisheries field partner to co-design and test an agent-assisted pilot and establish baselines. Status says the current HTML is not production infrastructure and has no live government verification, provider dispatch, sensor data, payment processing or independently measured NEER impact.

### Important evidence caveat

The deck's 0.82% physical loss / 6.41% market loss estimates are from the 2024 marine-fisheries study. Do not mix them with other figures mentioned in earlier conversations (10% farmer-level, 12% trader-level or 17.75% total loss) without checking the original papers, definitions, samples and locations. Those are not interchangeable measures.

### Deck gaps against Round 1 rubric

- **Market Research (25%):** The deck cites sector evidence but lacks primary research, producer price-share evidence, verified market size by participant/location, connectivity evidence at target sites, and a detailed competitor feature comparison.
- **Business Model (20%):** The deck openly says no payer or price is validated. It needs business interviews, a payer decision, agent commission funding and unit economics for each access tier.
- **Problem & Fit (30%):** The core operational issue is clear, but the agent model and no-smartphone access story are not yet prominent enough in the deck.
- **Feasibility (15%):** The workflow is reasonable, but the HTML demo must show one complete, reliable journey. Booth and USSD should be simulated/future unless actually integrated.
- **SDG (10%):** Targets are named; connect them to specific pilot indicators and do not imply achieved impact.

---

## 20. Latest HTML demonstration — feature inventory and implementation status

**Source:** `NEER-Intelligence-Demo.html`. The following is based on inspection of the supplied HTML/JavaScript source, not a complete production or cross-browser test.

### 20.1 Existing roles and modules

The role selector includes:
- Admin / Operations Manager.
- Fisher / Farmer.
- Collector / Trader.
- Service Provider.
- Buyer / Wholesaler.
- Community Agent.

Main visible modules include:
- Dashboard.
- Fish batches.
- Batch journey/details.
- Handovers.
- Rescue requests.
- Service providers/provider dashboard.
- Buyer incoming batches and transactions.
- Loss analytics.
- Reports.
- Users & roles.
- Trust & Verification.
- Agent Network.
- Community Agent dashboard and activity.
- NEER Intelligence.

### 20.2 Community Agent workflow present in the demo

The HTML includes:
- Agent dashboard with fictional agent records and coverage notice.
- Fisher registration.
- My Fishers list, scoped to the selected demo agent.
- Four-stage assisted catch workflow: select fisher, choose species, enter quantity/area/date/time/optional price note, review details.
- Agent-assisted batch creation.
- Confirmation initially marked Pending.
- Simulated fisher confirmation or dispute, with timestamps/method/history.
- Correction notes designed to append rather than silently overwrite.
- Agent receipt view.
- Community Agent Network admin view with fictional agents and division/district filters.
- Agent activity/audit information.

The demo explicitly says no real SMS, phone call or actual agent service is connected.

### 20.3 Trust & Verification and registration features present

The HTML includes a separate Trust & Verification workflow with:
- Individual and Business / Organization account type selection.
- Category and subtype-specific application fields.
- Capture Fisher and Aquaculture Farmer paths.
- Collector / Trader.
- Service Provider subtypes: Ice Supplier, Cold Storage Operator, Transport Provider, Logistics Company.
- Buyer / Wholesaler.
- Community Agent.
- Document checklist placeholders.
- Identity, business, professional-credential, eligibility and account-status dimensions.
- Admin views/tabs: Overview, Pending Applications, Individual Accounts, Organization Accounts, Document Review, Approved Participants, Expired Credentials, Suspended Accounts, Community Agent Applications and Verification Audit History.
- Organization records, owner/member records and employee/authorization workflow components.
- Document approval/correction/rejection actions, reviewer notes and audit history.
- Demo application statuses and sample records.

The demo contains fictional sample documents and local review states. It does not authenticate NIDs, trade licences, Fisher IDs, vehicle credentials or government records. “Verified” in the demo means fictional/manual demo review, not government certification.

### 20.4 NEER Intelligence present

The HTML includes a rules-based operational intelligence module:
- Batch risk scoring based on recorded risk/handling concerns, quantity differences and operational events.
- Explanation of the risk level and suggested actions.
- Quantity anomaly summaries.
- Route-pattern/loss insights.
- Provider recommendations.
- Human-review warnings: a quantity difference is not proof of theft or spoilage.
- The interface explicitly states that no AI API, model or backend is connected.

The demo also uses browser speech APIs in the NEER Intelligence guide:
- `SpeechRecognition` / `webkitSpeechRecognition` for optional voice questions where browser-supported.
- `speechSynthesis` for optional spoken responses.

This voice input is **not** currently integrated into structured batch registration. Do not say the prototype already supports Bangla voice-to-batch creation. Browser speech support and Bangla recognition vary by browser/device.

### 20.5 QR and persistence

- A custom JavaScript `qrMatrix()` / `qrSvg()` function generates an SVG QR-like code encoding `NEER:BATCH:<batch-id>`. Do not describe it as fully verified scanner functionality until tested with independent phone QR scanners and linked to a safe public batch-lookup route.
- QR payload is intended to carry a batch reference, not NID or private document data.
- Main app records use browser `localStorage`; the agent network and trust workflow also use local browser storage keys.
- Data is fictional/local demonstration data. There is no production backend, shared database, real multi-user synchronization, secure authentication or protected document storage.

### 20.6 Missing or incomplete in the supplied demo

- No booth / three-tier assisted-access point simulator.
- No USSD/feature-phone menu simulator.
- No actual call-centre or telephony connection.
- No real SMS notifications.
- No agent commission, agent earnings or cost-per-transaction dashboard.
- No farmer price-share/value-chain economics view.
- No dedicated SDG impact indicator dashboard.
- No real Bangla voice-to-batch structured entry.
- No real government identity/licensing integrations.
- No live provider capacity/availability integration.
- “CatchCare” still appears in 27 source strings, while “NEER” appears 53 times; update remaining old branding/copy.

### 20.7 Code-level issues to fix/test in the latest HTML

These are findings from source inspection and should be re-tested in the browser after changes:

1. **Service Provider access gate is hard-coded to Ice Supplier.** The `protectedPage()` logic searches for an eligible Service Provider application with subtype `Ice Supplier`, which may incorrectly block approved Cold Storage Operator, Transport Provider or Logistics Company accounts. Gate access by the logged-in provider's own approved subtype and permissions.
2. **Required-document enforcement is incomplete.** The eligibility helper checks account status, category eligibility, identity, business, service credentials and some expired documents, but it does not consistently enforce that every mandatory document for the subtype has been approved before application approval/privileges. Build an explicit required/optional document policy by category/subtype and enforce it during approval and every access check.
3. **Community Agent local reference is collected but not independently verified.** The agent application collects a reference field and training status, but there is no separate persistent local-reference review dimension in the eligibility decision. Add explicit reference and operating-area review statuses, reviewer identity and reason. Agent activation must require identity, reference, operating-area, training, category eligibility and admin approval.
4. **Organization linkage should fail closed.** The eligibility helper should not silently skip organization status checks if an application points to a missing organization record. Require a valid linked organization and an active authorized member before enabling organization privileges.
5. **Role selection is simulated, not authentication.** The top-bar role selector allows switching demo personas. This is acceptable for a frontend demonstration but is not production login/session security. Explain this limitation and never claim production-grade backend authorization.
6. **Documents are demo placeholders, not secure uploads.** No real document storage or government verification is connected. Do not enter real NID or sensitive documents into this demo.
7. **Audit and status synchronization need end-to-end tests.** Verify that application approval, suspension, reactivation, training/reference status and linked Agent Network status never diverge.
8. **QR scanner interoperability must be independently tested.** Verify that generated SVGs are scannable and resolve to a safe batch information view; do not rely solely on the visual appearance.
9. **Brand cleanup:** replace all residual CatchCare labels with NEER where appropriate.

Do not state that these issues are fixed unless a new source file or browser test proves it.

---

## 21. Research and product priorities for the next assistant

### Highest-priority research gaps

1. Actual price formation and producer share of final price by species/location.
2. Whether observed margins are legitimate costs/commission or avoidable/opaque charges.
3. Dadon/advance-credit relationships and whether they restrict producer choice of buyer.
4. Current transaction record methods and real weight/quantity dispute frequency.
5. Which businesses gain measurable value from batch verification/reconciliation and will pay.
6. Who funds agent commissions, at what level, and how many verified transactions an agent can process.
7. Whether existing bKash/MFS agents or independent local entrepreneurs would actually offer NEER services.
8. Which specific areas lack suitable physical agents and whether a booth is justified.
9. Site-specific mobile/broadband connectivity, power reliability, daily demand and booth costs.
10. Current competitor features and deployment, especially FOAB E-Traceability.

### Practical first research round

The full ChatGPT research methodology proposes a 10-week study, but the immediate practical discovery starting point is:
- 8 fishers/farmers.
- 4 collectors/traders.
- 3 buyers/wholesalers.
- 3 service providers.
- 4 potential agents.
- 3 fisheries/development-sector representatives.
- Total: 25 discovery interviews.

Also trace at least one real fish lot end-to-end, with consent and anonymized records.

A larger validation plan, if budget and time permit:
- 60–80 in-depth interviews.
- 400 structured survey respondents (not automatically nationally representative).
- 30–40 lot traces.
- 7–14 day diaries for selected farmers/traders.
- 12–16 agent usability tests.
- 24–36 assisted-booth usability tests.
- 12 site connectivity audits.
- 40–60 commercial pricing prospects.
- 10–12 week operational pilot at 3–4 locations.

### Proposed geographic clusters

Candidate contexts, not fixed deployment commitments:
- Inland aquaculture: Mymensingh, Jashore or Rajshahi.
- Haor/river fisheries: Sunamganj or Kishoreganj.
- Coastal/estuarine fisheries: Khulna, Bagerhat or Patuakhali.
- Remote/char communities: selected Bhola or Noakhali sites.

### Agent and booth model decisions

- Independent NEER agents are separate from buyers/traders.
- Default access model: physical agent using their own smartphone.
- Tier 2: broadband/local-connectivity booth with remote human agent.
- Tier 3: solar + battery + satellite only for genuinely underserved sites where justified by an actual audit.
- Sensor wakes display only; it does not automatically activate mic/camera or place a call.
- Remote support should be voice-first; video is optional.
- A digital scale could improve weight capture; temperature logging is only a handling indicator, not freshness certification.
- Use existing Union Digital Centres, market facilities or community buildings where feasible.
- Keep the booth a targeted option, not a nationwide default.

### Business model hypotheses

Fishers' basic access/registration should be free at point of use.

Potential payers:
- Buyers/wholesalers/processors for reliable batch and transaction records.
- Collection centres/trading businesses for workflow/reconciliation/reporting.
- Service providers if NEER generates measurable customer/service-management value.
- NGOs/government/development partners for pilot deployment and measurable public-benefit access.

Possible models:
- Fixed fee per completed, verified batch/transaction.
- Monthly organization subscription.
- Service-provider subscription.
- Institutional service contract.
- A hybrid only if it is simple and supported by evidence.

Prefer testing a fixed agent service fee over a percentage of fish sale value. Do not pay merely for creating a batch; reward completed verified activity. No pricing or payer has been validated yet.

NGO/government grants are pilot/deployment funding, not recurring commercial revenue. BRAC, WorldFish and government bodies are prospects only; no partnership is confirmed.

### Impact metrics

Keep these separate:
- Physical loss (kg).
- Quality downgrade (kg and price reduction).
- Market-related price loss.
- Dispatched/received quantity variance.
- Farmer's share of final price.
- Farmer's net sale value per kg.
- Rescue response/resolution time.
- Repeat use.
- Cost per verified transaction.
- Agent net earnings.
- Booth uptime and cost per completed session.

---

## 22. Rubric-based gap summary

Official Round 1 weighting:

1. **Problem & fit (30%)** — core problem and workflow are clear; strengthen the assisted-access story and explain root causes precisely.
2. **Market research (25%)** — largest evidence gap: producer price share, actual market size, primary pain-point evidence, current competitors and location-specific access data.
3. **Business model (20%)** — second major gap: payer, agent commission funding, willingness to pay and tier-specific unit economics remain hypotheses.
4. **Feasibility/mockup (15%)** — current HTML has many workflows, but should focus the judge demo on one complete batch journey. Booth/USSD are not in the uploaded HTML and should be simulated only if added.
5. **SDG (10%)** — SDG 12.3 is the main fit; connect it to measurable pilot baselines and distinguish intended impact from achieved results.

Demo Day priorities are different:
- Working Product 35%.
- Business Model/Scalability/Practicality 30%.
- AI Integration 15%.
- Real Problem/SDG 10%.
- Presentation 10%.

The team should protect the core working product and business economics. Do not attempt to implement the entire agent network, USSD, three booth tiers, sensors, voice, dashboards and all future integrations at once.

---

## 23. Source hierarchy, evidence rules and unresolved assumptions

### Source hierarchy

When helping with this project, use this priority order:
1. **Official Aethermind rulebook PDF** for competition rules and dates.
2. **Latest uploaded NEER pitch deck PDF** for the current submitted pitch content.
3. **Latest uploaded NEER HTML** for actual prototype features and source-code behavior.
4. **MHTML conversation exports** for the project's history, ideas and earlier discussion.
5. Interim handoff Markdown files as summaries, not higher authority than the original files.

If a source contradicts an earlier assistant summary, correct the summary.

### Evidence labels

Every important statement should be identified internally or in research output as one of:
- **Official rule** — stated in the rulebook.
- **Documented external evidence** — supported by a named source, date, scope and method.
- **Prototype behavior** — visible/implemented in the current HTML.
- **Interview/survey evidence** — actually collected from identified respondent groups.
- **Working hypothesis** — plausible but not validated.
- **Design proposal** — proposed NEER behavior not yet built.
- **Simulation** — demo-only behavior or sample data.
- **Unknown / to verify** — no reliable evidence yet.

### Do not make these claims without evidence

- NEER is the first fisheries traceability platform in Bangladesh.
- All middlemen inflate prices or are unnecessary.
- NEER will guarantee higher farmer prices or lower consumer prices.
- Every discrepancy indicates theft or spoilage.
- All fishers lack smartphones or digital literacy.
- Most villages have reliable broadband.
- Starlink is available/affordable at a particular proposed site.
- BRAC, WorldFish, DoF or any NGO/government body has agreed to fund or partner with NEER.
- NEER has nationwide agents or operational booths.
- A demo verification status is government certification.
- The prototype has real AI, SMS, telephony, USSD, secure identity verification or live provider dispatch.

### Research integrity

- Verify each figure against its primary source before using it in a deck.
- Record year, geography, sample size, definition and method.
- Do not generalize a marine-fisheries statistic to all inland, aquaculture and marine production.
- Do not mix physical loss, quality loss and market loss.
- Do not treat a purchase-to-resale price difference as profit.
- Interview farmers independently of buyers/traders when discussing disputes or pricing.
- Use informed consent, anonymized data and no real NID collection for research.
- Use “low digital literacy” rather than “uneducated”.
- Do not invent interviews, market prices, partner commitments or financial projections.

---

## 24. Working instructions for ChatGPT and Claude

When continuing work:
- Start from this handoff; do not ask the user to repeat the project background.
- Be direct, concrete and honest. The user prefers actionable help rather than vague encouragement.
- When files are attached, inspect the current source file rather than relying only on this summary.
- Keep current vs proposed vs simulated functionality distinct.
- For fresh statistics, laws, competitor status, telecom availability/pricing or current programme information, browse and cite authoritative current sources.
- When preparing code-agent prompts, instruct the agent to inspect and preserve the existing project before changes.
- When preparing a pitch, align it with the exact official rubric and seven-page/three-minute limits.
- Keep the project focused on assisted transaction records, handover accountability, quantity reconciliation, operational support coordination and measurable loss outcomes.
- Treat the independent community agent as a separate service-access role, not a buyer.
- Treat remote booths and USSD as targeted/future or simulated unless actual integrations exist.
- Do not use the old CatchCare name except when explaining project history; current branding is NEER.
- Current team identity is HIGH_LATENCY.
- Do not include university or department information in pitch materials unless the user explicitly asks.

### The key strategic question

**Will businesses pay enough for reliable transaction records, lower dispute/administration costs and better operational coordination to fund an inclusive access network for fishers?**

Research must answer this before NEER commits to nationwide agents or booths.
