# NEER Final Research Report

**Prepared:** 2026-12-04  
**Project:** NEER (নীর)  
**Team:** HIGH_LATENCY  
**Event:** Aethermind 2026

## Executive summary

NEER is a proposed Bangladesh fisheries transaction-accountability and operational-coordination network. The strongest defensible position is not a marketplace or a freshness product. It is an assisted-access record that follows a fish batch across registration, confirmation, custody, receipt reconciliation and batch-linked support.

The supplied HTML demonstrates an interactive frontend with fictional data and browser-local storage. It does not constitute a production backend or real AI system. The team should prioritize one reliable batch journey rather than attempting nationwide agents, USSD, booths, sensors, live payments and every dashboard at once.

Secondary evidence supports the importance of post-harvest loss and operational coordination, but does not prove NEER's specific customer demand or impact. The team has no completed primary interviews, pilot baseline, validated payer, price or unit economics.

Three 2024–2026 research findings are useful:

1. Mandal et al. 2024 estimated 0.82% physical and 6.41% market loss in a marine-fisheries sample of 1,132 respondents.
2. Islam et al. 2026 estimated approximately 10% farmer-level and 12% trader-level post-harvest loss in Greater Sylhet, including physical, quality and market categories.
3. FOAB operates a documented shrimp/prawn traceability initiative, so NEER must not claim to be Bangladesh's first fisheries traceability system.

These figures are not interchangeable national estimates.

## Project understanding

NEER should connect:

- fishers/farmers;
- independent community agents;
- collectors/traders;
- buyers/wholesalers;
- ice, storage and transport providers;
- operations/admin.

The intended core workflow is batch creation, producer confirmation, dispatch, receipt reconciliation, issue reporting and recorded resolution.

The agent is not a buyer or trader. The recommended payer and commission model remain hypotheses.

## Problem validation

The literature identifies insufficient ice, storage, insulated containers, transport, handling and delayed marketing. It also identifies market-force and quality-related value loss.

The project-specific problem hypothesis is that fragmented weight, custody and support records create avoidable disputes and response delays. It has not been confirmed through NEER field research.

## Sector and value-chain findings

Bangladesh fisheries include capture, aquaculture and marine production; the actor system includes fishers, farmers, collectors, paikers, aratdars, wholesalers, retailers, processors and exporters.

Middlemen may provide aggregation, weighing, bagging, holding, transport and market access. They also may impose credit, deductions or bargaining disadvantages. NEER should measure costs and disputes rather than portray every intermediary as exploitative.

## Digital inclusion

The defensible approach is assisted access:

- an independent community agent;
- Bangla read-back and simple confirmation;
- a physical or printed receipt if possible;
- optional phone/voice confirmation;
- future USSD/IVR only after telecom integration;
- a booth only if local access gaps justify it.

Exact population-wide mobile and broadband percentages should not be presented as facts about fishers.

## Competitors

FOAB is a direct documented traceability initiative for shrimp/prawn. Macher Gari is adjacent transport coordination; BongoAgro is an academic/project concept rather than independently validated commercial impact. Paper records, calls and messaging remain actual substitutes.

NEER's differentiation must be proven by hands-on field testing and feature comparison.

## Market sizing

NEER should start with a selected cluster:

`SOM verified batches/year = cluster batches/year x reachable share x completed-verification share x repeat-use share`

Producers may be free users. B2B accounts, not total fishers, are the paying market.

Likely payer candidates are wholesalers, processors, collection centres and service providers. Institutional funding may support a pilot but is not recurring commercial evidence.

## Business model

Recommended validation:

- fixed fee per completed and verified batch;
- monthly B2B subscription;
- hybrid only if tested and simple;
- basic fisher/farmer access free;
- agent payment for completed verified activity;
- no percentage of fish sale value before evidence.

No BDT price or willingness-to-pay result is available.

## Technical and AI feasibility

The one-journey Demo Day MVP is:

1. participant/batch registration;
2. Bangla read-back;
3. confirmation/correction;
4. dispatch;
5. receipt;
6. reconciliation;
7. issue/rescue;
8. outcome/audit.

Bangla voice-to-batch is feasible only with explicit missing-field handling and deterministic validation. The model must not invent data.

## SDG alignment

- Primary: 12.3.
- Supporting: 2.3 and 8.3.

Track physical loss kg, quality downgrade kg/value, market-related loss, quantity variance, producer net sale value/kg, rescue response time, repeat use and cost per verified transaction.

## Primary research plan

Start with 25 discovery interviews and one lot trace:

- 8 producers;
- 4 collectors/traders;
- 3 buyers;
- 3 service providers;
- 4 potential agents;
- 3 sector representatives.

No interviews should be reported as completed until real notes exist.

## Hackathon strategy

Round 1 gaps are market research and business validation. Demo Day gaps are working product and practical revenue/economics.

Before 11 December 2026 12:00 PM, the team may only prepare/static mockup and documentation. All backend, database, API and AI implementation must occur in the build window and comply with the official commit rules.

## Prioritized improvements

1. select and confirm one pilot cluster;
2. conduct the 25-interview discovery round;
3. trace at least one fish lot end to end;
4. choose one payer candidate and one revenue model;
5. build one complete batch journey;
6. add Bangla read-back and voice candidate fields;
7. remove all residual CatchCare labels;
8. add deterministic role, verification and audit controls;
9. test QR and handoff reconciliation across devices;
10. replace unsupported loss and access statistics.

## Risks

- no real field evidence;
- unvalidated payer/price;
- digital exclusion;
- agent conflict or fake-entry incentives;
- dadon/credit restrictions;
- provider capacity failure;
- backend and AI build delay;
- claims too strong for limited evidence;
- competitor feature overlap.

## Questions requiring confirmation

1. Is fisheries confirmed under Agriculture/Agritech?
2. Is the HTML the latest prototype?
3. Is a real GitHub repository already created on/after 25 November 2026?
4. Which cluster will be the first pilot?
5. Which buyer or institution could serve as the first payer?
6. Will agents be paid by the team, buyer or institution?
7. What is the minimum backend scope for Demo Day?
8. Which member will own Bangla voice and deterministic extraction implementation?
9. Are any field interviews already completed outside this folder?
10. Is a partner or institution willing to support a 30-day pilot?
