# HANDOFF 1 — Build the NEER infographic video page

**Paste this whole file into a fresh Claude chat, then attach the files listed in section 9.**
You are continuing a project. Do not ask me to repeat the background. Build the deliverable in section 5.

---

## 1. Project in one paragraph
**NEER (নীর)** is a Bangladesh fisheries-supply-chain app: one shared record per fish batch (agent-assisted registration, fisher confirmation, handover and weight reconciliation, rescue requests for ice/storage/transport, audit trail). Team **HIGH_LATENCY**, competing in **Aethermind 2026** (BRAC University). I need a **video pitch of 3:00 maximum**, published as unlisted YouTube. I will screen-record a self-playing web page that you build, then upload it.

## 2. What already exists
- **AI voiceover**, already trimmed and sped up: `narration_1.06x.wav`, **171.9 s (2:52)**. Four parts joined with 0.25 s gaps. This audio is the master clock for everything.
- **Logo files** (from my own design): `neer-icon.svg/png`, `neer-logo-dark.svg/png`, `neer-logo-light.svg`. Three light-teal waves on a deep blue-teal square.
- **Real-world clips** (Bangladesh fish ghats, boats, ice, trucks). I will cut and clean these separately (see Handoff 2). Assume cleaned files named `scene_*.mp4` (1920x1080, 30 fps, muted, short). **The page must work even when a clip is missing** (fall back to the gradient background).
- **Reference style** (a winning-style video from a previous hackathon): dark slides; small brand pill top-left and event label top-right; a Bangla headline whose second half is in the accent color; product shown as **cards** (phone frame, stat boxes, chart line, status chips) instead of screen recordings; a **rounded dark caption pill** at the bottom with Bangla subtitles synced to voice; a very faint, blurred photo/footage texture behind the slide; big numbers; gentle fade/slide animation.

## 3. Visual system (from my logo, NOT the reference's green)
| Role | Value |
|---|---|
| Background | gradient `#0a2c3a` to `#14566a` (deep blue-teal, never pure black) |
| Accent | teal `#1fa9ac` |
| Highlight / big numbers | aqua `#8fe6dc` |
| Text | near-white with slight teal tint `#eaf6f7` |
| Muted text | `#8db3bb` |
| Warning chip (discrepancy / rescue) | amber `#e0a94a` (use sparingly) |
| Cards | rgba white 4-6% fill, 1px rgba aqua 15% border, radius 16-20px, soft shadow |
- Fonts: **Noto Sans Bengali** (Bangla), **Inter** or system sans (English/numbers). Embed or fall back safely; if you use Google Fonts, also include a local fallback stack, because I may record offline.
- Stage is a fixed **1920x1080** canvas scaled to fit the window (letterbox if needed). Hide the mouse cursor during playback.
- Logo: `neer-icon` in the top-left pill with "NEER" text; `neer-logo-dark` full-frame on the opening and closing beats. Tagline from the logo: **"One batch. One record."**
- Top-right label: "Aethermind 2026 · Team HIGH_LATENCY".

## 4. Content rules (judges will read this; do not break them)
1. Every product scene shows a small label: **"Prototype demonstration · Sample data"**.
2. The QR on the receipt card is **decorative**, not scannable. Label it as a sample.
3. Never say a weight difference is theft or spoilage. Say "difference recorded, reason noted".
4. SDGs are an **intended contribution**, not achieved impact. Targets: **12.3** (primary), **2.3**, **8.3**.
5. **No statistics** unless I give you a verified one. Do NOT use the 10.21% / 12.31% figures anywhere. Marine-study figures (0.82% physical, 6.41% market loss) are *not* national averages; leave them out unless I ask.
6. Do not claim "first", "nationwide", real USSD, real booths, live SMS, real AI, government verification, or confirmed partners (BRAC, WorldFish, DoF are NOT confirmed).
7. Fisher confirmation is required before a record is final; corrections are append-only and audited.
8. No mention of university or department. Basic fisher registration is free.

## 5. Deliverable
One **self-contained HTML file** (CSS and JS inline, no build step) `neer_video.html` that:
- Loads `audio/narration_1.06x.wav` and plays it; **all scene timing is driven by `audio.currentTime`** (not setTimeout), so it stays in sync.
- Opens on a title/"Press Space to start" screen (so recording starts cleanly), then plays all scenes automatically and ends on the closing logo frame at about 2:52.
- Has an editable **`TIMELINE` array at the top** of the script: `{id, start, end, clip, headline, highlight, caption[]}` so I can retime without touching code. Captions are an array of `{t, text}` lines inside each scene.
- Developer keys (hidden from view unless pressed): `D` toggles an on-screen clock and scene id; `←/→` jump scenes; `Space` pause/play; `M` logs the current time to the console so I can retime.
- Background video per scene is **muted, looping, dimmed (about 25-35% opacity), slightly blurred (4-8px)**, with a dark gradient overlay. Missing file = plain gradient, no error shown.
- Smooth fade/slide-in for cards (about 400-600 ms), no flashy effects.
- Works in Chrome. Test it by loading it in a headless browser if you have a code tool, and fix console errors.

## 6. Scene plan (timings are **estimates** from part lengths; keep them in `TIMELINE` so I can adjust)
Audio parts (1.06x file): Part 1 0:00-0:32 · Part 2 0:33-2:10 · Part 3 2:10-2:34 · Part 4 2:34-2:52.

| # | Time | Scene | Infographic (build with HTML/CSS) | Background clip (cleaned) |
|---|---|---|---|---|
| 1 | 0:00-0:16 | Hook question | Big Bangla question headline; three "hand-to-hand" dots animating along a line; kg figure fading down with each handoff (**illustrative**, no real numbers) | `scene_hook_*.mp4` (sunrise boats, ghat) |
| 2 | 0:16-0:32 | Intro | `neer-logo-dark` lockup, team name, one-line problem: records live in notebooks, phones, memory | ghat / auction clip |
| 3 | 0:33-0:51 | Step 1 Record | Agent entry card: species, quantity, place, time (sample values); "agent registers for the fisher" | `scene_record_*.mp4` (hilsa catch, river boat) |
| 4 | 0:51-1:09 | Step 2 Consent | Phone-frame card with Bangla read-back and two buttons: Confirm / Dispute; a "Pending to Confirmed" status chip | none (dark plain) |
| 5 | 1:09-1:24 | Step 3 QR receipt | Receipt card: batch ID, species, weight, decorative QR, "no personal data in the QR" | none |
| 6 | 1:24-1:46 | Step 4 Match | Two bars: **sent** vs **received**; a difference chip "reason noted"; handover timeline with 3 nodes | `scene_match_*.mp4` (arot, ice transport) |
| 7 | 1:46-2:02 | Step 5 Rescue | Rescue request card: issue (ice/storage/transport), status chips Pending / Accepted / In Progress / Completed with one highlighted | `scene_rescue_*.mp4` (icing, cold truck) |
| 8 | 2:02-2:10 | Audit + tech line | Audit-trail list (who / what / when, append-only) + small admin dashboard; footnote "interactive prototype, sample data" | none |
| 9 | 2:10-2:34 | SDG | Three badges **12.3** (large), **2.3**, **8.3**, each with a one-line intended contribution; "measure loss instead of guessing it" | `scene_sdg_*.mp4` (aerial boats) |
| 10 | 2:34-2:52 | Future plan | Pilot card "1 ghat · 3-5 agents · 30 days"; free basic service for fishers; then closing logo + "One batch. One record." | `scene_future_*.mp4` (ghat, transport) |

Show only ONE main idea per scene. Headlines are short (max about 8 Bangla words) with the second half highlighted in teal.

## 7. Captions
Bottom caption pill, Bangla, max about 2 lines, synced to speech. **Use the exact wording I spoke.** Paste the four voiceover texts here before you start:

```
PART 1 TEXT: [PASTE]
PART 2 TEXT: [PASTE]
PART 3 TEXT: [PASTE]
PART 4 TEXT: [PASTE]
```
If I forget to paste them, use the baseline script below, tell me clearly that captions may not match the audio word for word, and make them easy to edit.

**Baseline script (the version the voiceover was based on):**
- Part 1: "এক ঝুড়ি মাছ। ঘাট থেকে বাজার, এর মধ্যে হাত বদলায় কতবার? আর প্রতিবার হাত বদলের সঙ্গে কমে যায় কত কেজি, কত টাকা? কেউ জানে না। কারণ হিসাব আছে খাতায়, ফোনে, আর মুখের কথায়। আমরা HIGH_LATENCY। আমাদের সমাধান NEER। মাছের প্রতিটি চালানের নির্ভরযোগ্য ডিজিটাল রেকর্ড।"
- Part 2: ধাপ ১ রেকর্ড (প্রজাতি, পরিমাণ, স্থান, সময়, এজেন্টের হাতে); ধাপ ২ সম্মতি (বাংলায় পড়ে শোনানো, জেলে নিশ্চিত বা আপত্তি করেন, সম্মতি ছাড়া রেকর্ড চূড়ান্ত নয়); ধাপ ৩ কিউআর রসিদ (ইউনিক ব্যাচ আইডি, শুধু ব্যাচের পরিচয়, ব্যক্তিগত তথ্য নয়); ধাপ ৪ মিলিয়ে দেখা (পাঠানো বনাম প্রাপ্ত ওজন, গরমিলের কারণ লেখা হয়, পার্থক্য দেখেই চুরি বা নষ্ট বলা হয় না); ধাপ ৫ রেসকিউ (বরফ, কোল্ড স্টোরেজ, পরিবহনের সমস্যায় অনুরোধ, সেবাদাতার কাছে পৌঁছানো ও অগ্রগতি অনুসরণ); অডিট ট্রেইল; ডেমো নমুনা তথ্যের ইন্টারঅ্যাকটিভ ফ্রন্টএন্ড, পরে ব্যাকএন্ড, ডেটাবেস, ভূমিকা-ভিত্তিক প্রবেশাধিকার ও বাংলা ভয়েস-সহায়তায় এআই এন্ট্রি (সংরক্ষণের আগে এজেন্ট ও জেলের সম্মতি)।
- Part 3: "মূল লক্ষ্য এসডিজি ১২.৩ — খাদ্য অপচয় ও আহরণ-পরবর্তী ক্ষতি কমানো। সঙ্গে ২.৩ ও ৮.৩। যা মাপা যায় না, তা কমানো যায় না।"
- Part 4: "একটি ঘাট, তিন থেকে পাঁচজন এজেন্ট, ৩০ দিনের পাইলট। পরে দূরবর্তী এলাকার জন্য এজেন্ট-সহায়তাপ্রাপ্ত বুথ। জেলেদের জন্য মৌলিক সেবা বিনামূল্যে। NEER: প্রতিটি হাতবদলে হিসাব, প্রতিটি ধাপে জবাবদিহি।"

## 8. Process for you (Claude)
1. Read this file and the attachments. Reply with a 5-line plan and any blocker (for example "captions text missing"). Do not ask more than 2 questions.
2. Build `neer_video.html`. Keep scenes simple and polished rather than many and busy.
3. If you can run code: serve the folder, load the page in a headless browser, check no console errors, and screenshot 3-4 scenes to verify layout and Bangla rendering.
4. Hand back: the HTML file, the folder structure I must use (below), and a short "how to record" note (1920x1080, OBS, start with Space).

**Folder structure I will use**
```
neer_video/
  neer_video.html
  audio/narration_1.06x.wav
  clips/scene_hook_1.mp4 ... (cleaned clips, names may differ; list them in a CLIPS map at the top of the script)
  logo/neer-icon.svg  neer-logo-dark.svg
```

## 9. Attach to the chat
`narration_1.06x.wav` (optional, only needed if you can test playback), the logo zip, and this file. Do not ask me to upload the video clips; use filenames only.

## 10. Disclosure reminder (for my README, not the video)
AI voiceover, stock/news-channel footage as dimmed backdrop, and AI assistance in building the page must be listed in the repo README.
