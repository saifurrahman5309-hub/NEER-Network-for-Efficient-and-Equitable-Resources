# Technical and AI Feasibility

## 1. Supplied prototype

The HTML is a self-contained static demonstration:

- role navigation;
- local batch and rescue workflows;
- Trust & Verification sample screens;
- rule-based batch-risk explanations;
- browser speech API hooks;
- localStorage persistence;
- QR-like SVG display.

It has no production backend, database, authentication, API, real AI, live provider dispatch or synchronization.

## 2. Hackathon-feasible target

The highest-priority build is one complete batch journey:

1. register/confirm participant;
2. create batch;
3. confirm in Bangla;
4. dispatch and receive quantities;
5. reconcile variance;
6. report an issue;
7. update rescue status;
8. produce a receipt/audit trail.

Implement deterministic permissions and calculations. Do not build every future access tier.

## 3. Bangla voice-to-batch

Feasible architecture:

1. browser or service captures Bangla audio;
2. speech-to-text produces a transcript;
3. extraction model proposes candidate fields;
4. deterministic rules validate units, required fields and plausible ranges;
5. missing fields remain missing;
6. system reads the draft in Bangla;
7. user/agent confirms or corrects;
8. only the confirmed structured record is saved.

The model must never invent species, weight, date, location, price or identity.

## 4. AI scoring rule

NEER should not claim AI integration if it merely wraps a prompt API. Meaningful integration should include extraction, validation, confirmation, explanation and reproducible output.

## 5. Roadmap exclusions

- real freshness or spoilage prediction;
- theft detection from quantity variance;
- live USSD/telephony;
- nationwide booth/satellite network;
- government certification;
- live government identity verification;
- sensor-driven automatic calls or audio recording.

## 6. Prototype risks

- role selector is not authentication;
- localStorage is device-local;
- QR payload is not verified or linked;
- residual CatchCare strings remain;
- required-document enforcement is incomplete;
- service-provider access rules need subtype-level checks;
- organization and audit synchronization require tests.
