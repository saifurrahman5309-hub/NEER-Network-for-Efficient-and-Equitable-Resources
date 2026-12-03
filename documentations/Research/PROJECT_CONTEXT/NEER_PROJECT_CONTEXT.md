# NEER Project Context

## 1. Project identity

- **Project:** NEER (নীর)
- **Previous name:** CatchCare
- **Team:** HIGH_LATENCY
- **Team members listed in project materials:** Md. Saifur Rahman (team leader), Md. Azraful Alam, Wasifur Rahman and Rafiul Alam
- **Hackathon:** Aethermind 2026
- **Competition category:** Agriculture / Agritech is the apparent category, although the rulebook does not explicitly name fisheries
- **Repository:** Public GitHub repository expected by the competition; the current uploaded repository has no tracked application source identified

NEER is a Bangladesh-focused fisheries transaction-accountability and operational-coordination platform. It aims to make a fish batch's origin, handoff, quantity changes, handling exceptions and service requests visible in one shared record.

It is not historically or currently described as simply a fish marketplace, general pricing app or replacement for cold-chain infrastructure. Its strongest framing is an assisted-access record and coordination layer across participants.

## 2. Problem being addressed

The project proposes that fish-batch information is commonly fragmented across notebooks, calls, messages, memory and separate participant records. This may create:

- uncertain custody and dispatch/receipt quantities;
- disputed weights or deductions;
- lack of a durable batch-linked request for ice, transport or storage;
- difficulty reconstructing which participant held a batch and at what point value changed;
- limited records for physical loss, quality downgrade and market-related loss;
- limited access for people with low digital literacy, shared devices or feature phones.

The pitch deck states that software alone cannot repair cold-chain infrastructure, and NEER coordinates but does not own or guarantee ice, storage or vehicles.

These are proposed problem hypotheses. The supplied materials do not contain completed field interviews or a measured baseline.

## 3. Intended users and stakeholders

| Participant | Intended role |
|---|---|
| Fisher / farmer | Register or confirm catch, custody and outcome |
| Community agent | Assist registration and confirmation; help without acting as a buyer |
| Collector / trader | Record purchase, dispatch and custody handoffs |
| Buyer / wholesaler | Confirm received quantity, price and discrepancies |
| Service provider | Confirm ice, cold-storage or transport capacity and complete support requests |
| Admin / operations | Manage verification, permissions, audit records and disputes |
| Institutional partner | Potential pilot, access or deployment partner; no partnership is confirmed |

The agent is explicitly not intended to be a buyer or trader. This role separation is a project decision intended to reduce conflict of interest.

## 4. Proposed workflow

1. A producer visits an agent or assisted-access point.
2. Species, quantity/weight, location, date/time and relevant price notes are recorded.
3. NEER creates a batch reference and QR-like receipt.
4. The producer receives read-back or another accessible confirmation.
5. The producer confirms or disputes the details.
6. Collector/trader dispatch and buyer receipt quantities are recorded.
7. Quantity differences are reconciled with a reason.
8. Ice, storage or transport problems can create a Batch Rescue request.
9. Provider response status and outcome are recorded.
10. Final loss or sale outcome is linked to the batch for analysis.

## 5. Core features

### Current frontend demonstration

The `NEER-Intelligence-Demo.html` contains:

- role-based demo pages for admin, fisher, collector, service provider, buyer and community agent;
- batch creation and batch-detail views;
- dispatch/receipt reconciliation;
- batch split lineage;
- rescue request status;
- role-specific dashboards;
- participant registration and Trust & Verification sample workflows;
- organization, document-review and audit-history mock screens;
- rule-based “NEER Intelligence” batch-risk explanations;
- browser speech-recognition and speech-synthesis attempts where supported;
- fake QR/SVG-like output encoding `NEER:BATCH:<batch-id>`;
- English/Bangla interface switching.

The HTML is a self-contained frontend demonstration. The main and verification modules store demo records in browser `localStorage`. It has no real shared database, authentication, backend service, API integration, deployment service, SMS, telephony, USSD, live provider dispatch or production document storage.

### Implemented versus simulated

**Implemented in the demo:** interactive UI, role navigation, local fictional data, batch and handover workflows, rescue status changes, registration forms, verification-state simulation and rules-based explanations.

**Simulated:** nearly all person, organization and provider identities; batch transactions; confirmations; quantity reconciliation; provider availability; QR batch resolution; and the verification review process.

**Proposed:** three access tiers, Bangla voice-to-batch extraction, real USSD/IVR, live calls, real SMS, scale integration, temperature logging, live provider availability and sustainable commission funding.

**Not established:** real user research, confirmed payer, commercial pricing, partnership, field deployment or measured impact.

## 6. Access model

The intended default is a Tier 1 independent community agent using a personal phone. A Tier 2 booth with a remote human agent and local connectivity is a targeted fallback. A Tier 3 solar/battery/satellite booth is a last-resort concept for proven remote-access gaps.

USSD/IVR and hardware integration are explicitly future concepts unless a real implementation is demonstrated. A booth sensor may only wake a display; it must not start calls or activate microphone/camera without visible user consent.

## 7. Business model

The current source materials do not validate a payer or price. Candidate payers are:

- wholesalers/commercial buyers;
- processors/exporters;
- collection or trading businesses;
- service providers;
- institutional or development partners for pilot funding.

Producer/fisher basic registration and access should remain free. Candidate recurring models are organization subscription, fixed fee per completed verified batch, and a hybrid. Agent compensation is preferable as a fixed fee for completed verified activity, not a percentage of fish sale value. No BDT pricing is established.

Grant or NGO funding may support pilots but is not evidence of recurring revenue.

## 8. Technical architecture

No production architecture is implemented in the repository. The deck proposes but does not implement:

- secure backend and database;
- role-based authorization;
- protected document access;
- consent/audit trail;
- offline or low-connectivity handling;
- batch reconciliation and audit records.

The demo uses vanilla HTML/CSS/JavaScript and browser `localStorage`. No framework, package manifest or build tool is present.

## 9. AI and automation

The demo's “NEER Intelligence” is rules-based. It calculates risk using recorded risks, quantity variance and route/provider information and returns explanatory text. Optional browser speech recognition/synthesis is not structured Bangla voice-to-batch input.

A credible future design is:

1. Bangla speech;
2. speech-to-text;
3. AI proposes species/weight/location/time fields;
4. deterministic validation;
5. Bangla read-back;
6. agent/producer confirmation;
7. deterministic audit and reconciliation.

AI must not invent missing quantities, dates, prices or identities. No production AI service is present.

## 10. Research evidence in the project

Existing evidence is summarized in the pitch, handoffs and research report. Important figures include:

- Department of Fisheries 2023–24 production: approximately 5.018 million MT;
- Mandal et al. 2024 marine sample: 0.82% physical loss and 6.41% market loss;
- an estimated US$151 million annual marine-fisheries loss in that study;
- separate 2025 643-fisher marine study: 17.75% total loss in that sample;
- separate 2026 Greater Sylhet 65-farmer/95-seller/60-consumer study: approximately 10% farmer-level and 12% trader-level loss.

These figures cannot be averaged or presented as one national rate. All must be checked against primary sources before external use.

## 11. Competitors and substitutes

Known references:

- **FOAB Smart Fisheries E-Traceability:** direct, shrimp/prawn-focused traceability overlap;
- **Macher Gari:** historical/adjacent fish transport coordination initiative;
- **BongoAgro:** academic/project-level adjacent concept, not established as independently verified deployment;
- **Existing substitutes:** paper records, receipts, calls, messaging apps, trader networks and market-price portals.

NEER must not claim to be Bangladesh's first fisheries traceability platform.

## 12. SDG alignment

- Primary: SDG 12, Target 12.3
- Supporting: SDG 2, Target 2.3
- Supporting: SDG 8, Target 8.3

Proposed indicators include physical loss kg, quality downgrade kg/value, market-related loss, dispatch/receipt variance, producer net sale value/kg, rescue response and resolution time, repeat use, cost per verified transaction and agent net earnings.

These are proposed indicators, not measured impact.

## 13. Hackathon status

The rulebook makes the static frontend and documentation allowed before 11 December 2026 12:00 PM, while banning backend, database, API and AI/ML implementation until the build window. It requires a public GitHub repository created on or after 25 November 2026, an open-source license and disclosure of AI/APIs/tools.

The current demo is not a production product. The team would need a new build or substantial implementation during the 11–20 December build window, subject to the committee's rules.

## 14. Missing information

- actual field interviews and observed transaction records;
- validated customer segments and payer;
- validated pricing and willingness to pay;
- producer share of final price;
- selected pilot cluster;
- real agent economics;
- real booth costs and connectivity/power profile;
- competitor hands-on feature testing;
- production architecture and source repository;
- measured baseline and impact.
