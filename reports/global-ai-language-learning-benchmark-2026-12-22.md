# GLOBAL AI LANGUAGE LEARNING BENCHMARK

## A Comprehensive, Evidence-Based Investigation into the World's Best AI Models, Platforms, and Intelligent Language Tutors

**Verification date: 22 December 2026** · **Evidence window: sources published to 22 December 2026**
**Status: Expert-estimate benchmark. No live experiments were run against paid APIs or consumer accounts for this report (see §5.0). All scores are labelled estimates, not measured results.**

> **How to read the evidence labels used throughout**
> - **[VERIFIED]** — confirmed in official documentation, an official price/model page, or a peer-reviewed / quasi-experimental study found in web research.
> - **[PUBLISHED]** — a vendor-reported benchmark or company claim, not independently reproduced.
> - **[ESTIMATE]** — expert judgement triangulated from documentation, independent reviews and studies. Used for all 100-point scores.
> - **[UNKNOWN / NOT VERIFIED]** — the claim could not be confirmed; the report does not rely on it.
> - Prices are US, as checked at the verification date. Apps that do not publish price lists price at checkout; treat every price as *check before paying*.

---

## PART I — EXECUTIVE SUMMARY

### The headline finding

**No currently available system teaches a language comprehensively from A0 to C2.** Every candidate fails at least one load-bearing skill, and most fail two or three. The strongest general-purpose models (Gemini, ChatGPT) score highest overall (79 and 78 / 100, expert estimates), but neither provides phoneme-level pronunciation assessment, a guaranteed CEFR curriculum, spaced-repetition persistence, or a reliable memory of your recurring errors across months. The strongest dedicated pronunciation system (ELSA Speak) is English-only and is a trainer, not a course. The strongest habit-and-curriculum system (Duolingo) still leans on tap-the-tile lessons and has no word-by-word pronunciation scoring. The honest answer to "which single system should teach me everything?" is therefore: **none — a combination wins, by a clear margin, if you use each tool only for what it demonstrably does well.**

### The five findings that matter most

1. **General intelligence ≠ teaching ability.** Frontier text models explain grammar and writing remarkably well (independent studies in 2026 found ≥97% error-token accuracy on narrow grammar-correction sets [PUBLISHED/STUDY]). The same systems cannot reliably score a learner's actual spoken vowels, stress, or connected speech from audio, because their consumer voice modes are conversational, not diagnostic. Transcription is not pronunciation assessment.
2. **Live conversation has crossed a threshold; diagnosis has not.** Gemini Live (97 documented languages, sub-second latency claims, extended-thinking variant) and ChatGPT Live (region-specific voices, Study mode) are genuinely usable conversational partners. Claude voice is newer (50 languages as of 17 Dec 2026, non-English still beta) and counts against general usage limits. Grok voice (25+ languages) is functional but the weakest of the four on teaching structure.
3. **Pronunciation is a specialist market, and only one player is proven.** ELSA Speak's Speech Analyzer is the only system with peer-reviewed quasi-experimental evidence of segmental gains (e.g., 12-week study, n=60: accuracy 4.15→6.82 vs control 4.12→4.71 on a 1–9 scale; Vietnamese study, n=105: segmental error rate −13.3pp vs −4.1pp control, d=0.85) [VERIFIED studies]. Even there, human raters still catch errors the machine misses; it over-corrects and is English-only.
4. **Long-term memory is the industry's weakest link.** ChatGPT/Gemini/Claude memory and projects help within a session and across some sessions, but none publishes a guarantee that it remembers your error patterns over months, schedules reviews, or stops re-teaching mastered material. The platforms that do persist (Duolingo, LingQ, Busuu Mistake Repair, Speak Premium Plus) persist *inside their own narrow content*, not as a transferable learner model. A human, or your own notes, remain the only reliable long-term memory.
5. **Language coverage is a marketing number.** "130+ languages" (Talkpal) and "119–201 languages" (Qwen) describe text generation breadth, not teaching quality. Kurdish is the clearest counterexample: major text models answer in Kurmanji/Sorani to a degree, but as of April–November 2026, developers were still requesting official Kurdish (ckb) voice/transcription support in Gemini's Live and Transcribe APIs, and a Switzerland-based specialist, Mazdek AI, was launched precisely because mainstream voice support is insufficient [VERIFIED]. For Kurdish learners, a Kurdish-specialist stack is currently more honest than any general model.

### Bottom line (Part X preview)

| Question | Answer |
|---|---|
| Best overall AI language tutor (single system) | **Gemini (Gemini 3 Pro + Live), 79/100 — by 1 point over ChatGPT; within the ±5 estimation margin. Treat as a tie at the top.** |
| Most intelligent general-purpose model for teaching | **ChatGPT (GPT-5.x) and Gemini (3 Pro) jointly; Claude (Opus/Sonnet) is best for deep text work — grammar, writing, reading, advanced nuance.** |
| Most comprehensive A0→C2 | **No single system. The combination in §8/§11 beats every single system.** |
| Best for spoken interaction | **Gemini Live (breadth + latency) for most learners; ChatGPT Live (region voices + Study mode) for French/German/Japanese/Korean/Spanish/Hindi focus.** |
| Best for pronunciation | **ELSA Speak — English only. For other languages: no proven phoneme-level system exists; use Speak/Langua for feedback + human/native models for judgement.** |
| Best for long-term personalised learning | **Duolingo Super (habit + path) as the spine, with a general model as tutor-on-demand — neither alone suffices.** |
| Strongest combination | **Gemini or ChatGPT (conversation/grammar/writing) + ELSA (English pronunciation) + Duolingo Super or LingQ (habit, SRS, extensive input) + a dedicated SRS (Anki) for transferable memory.** |

**Confidence:** Medium for category-level ordering (speaking, pronunciation, grammar depth); Low–Medium for the 1–3 point gaps at the top. Re-run §12's toolkit before spending money: your target language, script and device change the answer.

---

## PART II — GLOBAL AI LANDSCAPE

### II.1 General-purpose AI models

| System (model vs app — keep them separate) | Underlying model(s) as verified Dec 2026 | Consumer app & access | Voice / multimodal | Agentic / tools | Teaching-relevant notes |
|---|---|---|---|---|---|
| **OpenAI — ChatGPT** | GPT-5.2 (Instant/Thinking/Pro) was the Dec 2025 flagship [VERIFIED]; GPT-5.2 was removed from ChatGPT on 12 Jun 2026 in favour of GPT-5.5-series models [PUBLISHED secondary]. Treat "GPT-5.x" as the current family; exact chat alias varies by plan. | Free (limited Live "Quip"), Go, **Plus $20/mo** (some trackers report $24 from 15 Jun 2026 — conflicting; check checkout), Pro $100/$200/$500 [PUBLISHED, conflict noted]. | **Live 1.2** (native audio); Advanced/Standard Voice retired 11 Dec 2026. Region-specific voices for 7 languages; 3 hrs/rolling-24h on Go/Plus, 15 hrs on Pro $100, unlimited on Pro $200 [VERIFIED, help centre]. Study mode quizzes instead of handing over answers. | Web search, memory, projects, file/image analysis, Codex. | Best-documented conversational tutor surface. Transcript is *not* verbatim — do not treat it as pronunciation evidence. |
| **Google — Gemini** | Gemini 3 Pro (text/multimodal); **Gemini 3.8 Live** (GA 15 Sep 2026), succeeded by **Gemini 4 Live** (11 Dec 2026) [VERIFIED]. Live built on Gemini 3 Pro, 128K context. | Free tier exists; **AI Pro $19.99/mo**, AI Ultra from $99.99/mo [VERIFIED]. | **Live API: 97 languages** [VERIFIED], 2,000+ preset voices, mid-conversation language switching, extended-thinking variant, proactive video. First-audio latency claimed 0.39s for Gemini 4 Live [PUBLISHED]. Transcription models support 85–93 languages. | Search grounding, Deep Research, Workspace (Docs/Gmail/Keep Live), tool use in background during audio. | Broadest native-audio coverage of any general model; strong transcription. No phoneme-level learner scoring. |
| **Anthropic — Claude** | Claude Opus 4.5 (24 Nov 2025, $5/$25 per MTok API) [VERIFIED]; Opus 4.5 deprecated 23 Nov 2026, superseded by Opus 5.6-series [VERIFIED docs]. Sonnet/Haiku families current. | Free (Haiku only in voice), **Pro $20/mo** (some listings $17/mo annual), Max/Ultra higher [PUBLISHED, range]. | Voice mode expanded **15 → 50 languages on 17 Dec 2026**; non-English beta; dictation 60 languages. Voice counts toward plan usage limits (no separate voice allowance). Live translation (beta, Pro/Max/Ultra). | Projects, memory, web search, tools (Gmail/Slack), computer use, documents/spreadsheets by voice. | Strongest *text* tutor: explanations, editing, long-form analysis. Weakest native-audio tutor of the big three. |
| **xAI / SpaceXAI — Grok** | Grok 4.x / 4.7 (Expert/Fast modes); Grok 4.1 Fast was removed from public pricing [PUBLISHED]. | Free voice with limits; Plus $8/mo, Premium $30/mo, Super $100, Ultra $200 [PUBLISHED]. | **grok-voice-3.0**: sub-second speech-to-speech, 28 voices, 25+ languages, $0.08/min API. Screen sharing in voice (Jun 2026). | Real-time X/web search, tool use in voice. | Fluent and cheap to enter; least evidence of pedagogical structure. Best as a second opinion / casual partner. |
| **DeepSeek** | DeepSeek-V3.2 (Dec 2025, incl. Speciale), DeepSeek-R1 reasoning family [VERIFIED]. 671B MoE, 37B active. | Free chat interface; low-cost API [VERIFIED]. | **No native voice tutor** in consumer chat as verified. Text-only for teaching. | Tool-use in V3.2; reasoning traces visible. | Strong Chinese/English reasoning; useful for grammar/translation drills. Hallucinations documented (2025 study: incorrect outputs across repeated trials, no uncertainty signal). Language-mixing in non-English prompts reported by DeepSeek itself. |
| **Alibaba — Qwen** | Qwen3 (119 languages) → Qwen3.5 (201 languages) → Qwen3.6-Plus [VERIFIED/PUBLISHED]. Apache 2.0, open weights. | Free via Qwen chat / local (Ollama); very low API cost. | Qwen3.5-Omni adds audio/video (256K context) [PUBLISHED]; consumer voice-tutor surface not comparable to Gemini/ChatGPT Live. | MCP, hybrid thinking mode. | **Best breadth-per-dollar for text** in low-resource languages (Swahili, Yoruba, Indonesian, Javanese, Haitian Creole). Traditional Chinese weaker than Simplified; hallucinations flagged in independent tests. Run locally for privacy/offline. |
| **Meta — Meta AI / Llama 4** | Llama 4 Scout (109B) / Maverick (400B total, 17B active) [VERIFIED model card]. | Free via Meta AI; open weights via providers. | Natively multimodal (text+image→text). **No native speech output tutor** in the model itself. | Tool calling, agentic use via providers. | Only **12 languages** supported for tuned use (Arabic, English, French, German, Hindi, Indonesian, Italian, Portuguese, Spanish, Tagalog, Thai, Vietnamese) despite 200-language pretraining [VERIFIED]. Good for self-hosted/privacy builds; not a ready tutor. |
| **Microsoft — Copilot** | Wraps OpenAI + Microsoft models; M365 Copilot separate. | Free tier; M365 plans paid. | Voice via Copilot app (model-dependent). | Office integration (Word/Excel/Outlook) is its real edge. | **NOT VERIFIED** as a language tutor: no CEFR curriculum, no pronunciation assessment. Valuable only for writing *inside* documents. |
| **Google LearnLM / Eedi (education specialist)** | LearnLM (Gemini-based, tutoring-tuned). | Via education partners only. | Text chat. | Human-supervised drafting (Eedi RCT). | Supervised LLM tutors beat human tutors on transfer (66.2% vs 60.7% new-problem success, n=165, 13–15yo, maths) with 0.1% hallucination after human review [VERIFIED study]. **Lesson: supervision and learner-history access — not raw model size — drive teaching quality.** |

**Landscape takeaway:** The market splits into (a) three serious native-audio generalists (Gemini, ChatGPT, and — newer — Claude), (b) text-only reasoners (DeepSeek, Qwen, Llama) whose value is breadth, cost and privacy, and (c) a long tail of "chatbot + SRS" apps that vary enormously in whether they teach or merely converse.

### II.2 Specialized language-learning platforms

| Platform | What it actually is | Languages | Price (US, Dec 2026) | Distinctive (if any) capability |
|---|---|---|---|---|
| **Duolingo Super** | Gamified path + SRS-lite + AI video calls. **Duolingo Max retired Nov 2026**; unlimited Video Call with Lily folding into Super [VERIFIED]. | Largest course catalogue of any dedicated app (40+ courses). | Super $9.99–$12.99/mo or $79.99–$119.99/yr (checkout-priced) [PUBLISHED]. | Habit engine; Explain My Answer free since Jan 2026; Video Call mobile-only, 6 languages. **No word-by-word pronunciation score.** |
| **Speak** | Spoken course + AI tutor; Premium Plus adds personalised lessons and mistake-based review [VERIFIED]. | English for 15 L1s; 6–8 languages for English speakers. | Premium $17.99/mo or $83.99/yr; Premium Plus $39.99/mo or $164.99/yr [VERIFIED store]. | AI Tutor Calls (8–10 min, remember past conversations, flag repeat mistakes; English/Spanish first, Premium Plus). |
| **Langua** | Voice-first calls with human-cloned voices; feedback reports; adjustable strictness. | 22 languages. | Communicate $19.99/mo or $149.99/yr; Unlimited $29.99/mo or $199.99/yr. Communicate caps 30 min/day calls [VERIFIED]. | Most natural call mode in independent reviews; assumes a foundation (weak for A0). |
| **Praktika** | Avatar tutors with personalities/accents; strictness setting. | 14 languages. | $9.99/mo; $59.99–$139.99/yr [PUBLISHED]. | Cheap avatar conversation; weaker grammar reference; no certificates. |
| **Talkpal** | Chat/call/role-play/debate across 130+ languages; 10 min/day free. | 130+ (breadth claim) [PUBLISHED]. | $19.99/mo or $119.99/yr [VERIFIED store]. | Breadth and free tier; feedback shallower than specialists. |
| **ELSA Speak** | Phoneme-level English pronunciation assessment + drills. | **English only** [VERIFIED]. | $19.99/mo; annual listings $71–$129.99 (promo-dependent) [PUBLISHED]. | Speech Analyzer: phoneme/stress/intonation scoring. Only system with quasi-experimental pronunciation evidence. |
| **Busuu Premium Plus** | CEFR courses + community feedback + AI Conversations (5 languages) + Mistake Repair. | 14 languages. | Premium ~$70/yr (web) to $138.99/yr (store); Premium Plus $139.99/yr [PUBLISHED, platform-dependent]. | Community correction + CEFR certificates (coverage uneven). |
| **Babbel** | Dialogue-based textbook-style course; grammar explanation in English; only 4 courses to B2 [VERIFIED]. | 14 languages, mostly European. | $17.99/mo or $107.99/yr, all languages [VERIFIED store]. | Best *written* grammar teaching among dedicated apps. No Japanese/Korean/Chinese. |
| **LingQ** | Extensive reading/listening with importable texts + audio; tap-to-save vocabulary. | ~30+ languages (content-dependent). | Premium $14.99/mo or $119.99/yr [PUBLISHED]. | Strongest extensive-input + personal vocabulary system; hard for complete beginners. |
| **Memrise Pro** | Native-speaker video + spaced repetition + AI Buddies. | 149-language claim; 24–34 official courses in store listings [PUBLISHED, inconsistent]. | $24.99/mo or $61.99/yr; Lifetime $329.99 [VERIFIED store]. | Cheapest annual Pro; AI chat judged stiff/formal in reviews. |
| **Mango Languages** | Library-funded courses, 70+ languages/dialects. | 70+ [VERIFIED]. | Free with library card (where subscribed). | **Best zero-cost route for unusual languages** where your library subscribes. No AI tutor. |
| **Mazdek AI** | Kurdish-specialist LLM/speech platform (Kurmanji, Sorani, Zazaki; Latin + Arabic scripts). | Kurdish varieties [PUBLISHED vendor]. | Free tier + Pro/Max [PUBLISHED vendor]. | Only Kurdish-native speech/TTS/grammar-correction system found. **Claims (220TB audio, 1,200+ voices) are vendor-supplied and NOT independently verified.** |

### II.3 Emerging technologies — what is real

- **Real-time conversational agents:** Real (Gemini Live, ChatGPT Live, Grok voice, Langua calls). Latency is no longer the barrier; *correction discipline* is.
- **Adaptive engines:** Real only inside closed apps (Duolingo path, Speak mistake-based review, Busuu Mistake Repair). General models adapt within a session; they do not maintain a validated learner model.
- **Automated pronunciation evaluation (ASPE):** Real for English (ELSA). For other languages, general-model voice feedback is qualitative ("your /ʃ/ sounded close") and is **not** phoneme measurement. [ESTIMATE]
- **Agentic long-term programmes:** Promising, unproven. No consumer product was found that autonomously plans an A0→C2 programme, tracks mastery for months, and re-plans — independently verified. Projects/memory in ChatGPT/Claude are scaffolding, not a curriculum engine.
- **AI-generated content:** Real and useful (graded texts, dialogues, drills) — but generated content inherits model error rates; human or second-model verification is required for anything high-stakes.


---

## PART III — TECHNICAL AND EDUCATIONAL COMPARISON

Scores are **expert estimates (0–10 per category)** converted with the mandated weights (Linguistic competence 12, Speaking 12, Listening 12, Pronunciation 10, Grammar 10, Vocabulary 8, Reading & Writing 8, Personalisation 10, Curriculum 8, Coverage 5, Reliability 5). Full table and arithmetic: `reports/scoring.csv`. Treat differences ≤5 points as ties.

### III.1 Linguistic competence (12 pts)
Frontier text models (Gemini 3 Pro, GPT-5.x, Claude Opus/Sonnet) are strong in high-resource languages — the GPT-5.2 System Card reports translated-MMLU scores of 0.88–0.91 across Arabic, French, German, Spanish, Japanese, Korean, Hindi, Swahili and others [VERIFIED]. Claude and GPT-5.x lead on explaining *why* an expression is unnatural, register contrasts, and literary/academic nuance. DeepSeek and Qwen are comparable for Chinese/English grammar work but degrade on idiom and dialect nuance. Dedicated apps mostly *present* correct language; they rarely *explain* it (Babbel is the exception for grammar). **Key distinction:** understanding a language (translation, QA) is consistently easier for these models than teaching it (sequencing, error diagnosis, re-teaching).

### III.2 Speaking and conversation (12 pts)
**Gemini Live** and **ChatGPT Live** lead: native audio (not STT→LLM→TTS), interruption handling, 97 vs 50+ languages, extended thinking during live speech (Gemini) and Study mode + region voices (ChatGPT). **Speak** and **Langua** are credible dedicated rivals for *practice discipline* (structured drills, post-call reports, strictness control) but narrower in language range and weaker at advanced nuance. **Claude voice** is the latecomer: 50 languages, beta, and it consumes general usage limits — good for a focused tutor session, poor as an unlimited speaking gym. **Duolingo Video Call** is short (~1–3 min) and mobile-only. No voice system was found that reliably corrects *pronunciation* while conversing; they correct grammar and vocabulary, and may flag intelligibility problems qualitatively.

### III.3 Listening comprehension (12 pts)
Gemini is the clear leader on the *technical* side: dedicated transcription models (85–93 languages, word timestamps, diarisation), Live listening with 97 languages, and generative listening exercises with questions. ChatGPT Live is a close second for conversation-based listening. **LingQ** leads on *pedagogy*: extensive listening with linked text and tap-to-learn. The critical caveat for all general models: **a transcript is not comprehension.** A model that transcribes your audio perfectly may still misjudge whether *you* understood it. Only systems that quiz you *without* showing the transcript (and vary accent, speed and connected-speech reductions) test real listening. General models can be prompted to do this (see §12, Test 4) but do not do it by default.

### III.4 Pronunciation and phonetics (10 pts) — the decisive category
Only **ELSA Speak** performs genuine phoneme-level assessment for a target language (English). Evidence: Lau (APLX 2023) found the Speech Analyzer "adequately accurate" on segmental/intonation errors but prone to over-correction and lacking context sensitivity; two quasi-experiments (Saudi Arabia, n=60, 12 weeks; Vietnam, n=105, 3 weeks) found large segmental gains vs controls [VERIFIED]. **All other systems score 1–6/10**: ChatGPT/Gemini/Claude/Grok voice can *hear* you and comment, but no public evidence shows they identify specific phonemes, stress errors or minimal pairs reliably. **Speak** and **Langua** give structured feedback and are second-best for non-English, but their phonetic granularity is not independently validated. **Practical rule: if pronunciation is your goal and your target is English, buy ELSA. If it is not English, no current system substitutes for a human teacher or native-speaker models plus a good accent coach — use AI for volume, humans for judgement.**

### III.5 Grammar instruction (10 pts)
Claude (Opus/Sonnet) and GPT-5.x lead: they can teach from first principles, contrast similar constructions, diagnose conceptual misunderstandings, and generate targeted drills. An independent 2026 ESP study found all six frontier models ≥97% accurate on 39 grammar error tokens (GPT-5: 100%) — but only when the prompt specified domain/register; with a generic prompt, GPT-4o recognised 4 of 18 technical terms vs 17 of 18 with domain-aware prompting [VERIFIED study]. **Lesson: prompt quality is part of the teacher.** Babbel leads among dedicated apps; Busuu's Grammar Review is useful but shallow; Duolingo teaches grammar implicitly. Dedicated apps under-teach the *reasoning* behind forms.

### III.6 Vocabulary acquisition and retention (8 pts)
**LingQ** and **Memrise** lead on retention mechanics (SRS, context, extensive input). General models are excellent *generators* of contextual vocabulary, collocations and graded flashcards — but they have **no persistent spaced-repetition engine**; without Anki (or LingQ/Duolingo), generated lists evaporate. Speak Premium Plus's mistake-based review is the best in-app retention feature found, but it is locked to Speak's six languages. Frequency-based selection: general models follow your prompt; they do not know the top-2,000-word lists unless you supply them (§12 gives the prompt).

### III.7 Reading and writing (8 pts)
Claude leads (long-form editing, style, academic writing, document analysis); Gemini and ChatGPT are close. **Writing feedback must explain, not rewrite** — all three can do this when instructed; by default they often just produce a corrected version, which teaches nothing. LingQ leads on reading (import real texts, level them, tap unknown words). Duolingo/Memrise are weak on writing beyond sentence-level exercises. **Reliability warning:** frontier models still produce fluent, wrong grammar explanations and mistranslations, especially in low-resource languages and dialectal material — verify C1/C2 idiomatic claims against a second system or a dictionary.

### III.8 Intelligence as a personal teacher (10 pts)
This is where the general models disappoint most. Within one session they adapt well. Across months, **no consumer system was found that publishes evidence of durable error-pattern memory, mastery tracking, or replanning.** ChatGPT memory + Projects and Claude Projects/Memory are useful scaffolding; Gemini's memory is similarly session-bounded in practice. Dedicated apps persist *progress* (streaks, levels, mistake queues) but not a transferable *model of you*. The Eedi/LearnLM RCT shows the fix: give the tutor the learner's 20-week history and supervise its drafts — then AI tutoring outperforms humans on transfer [VERIFIED]. **Until a vendor proves the same, run your own learner log (see §12, Test 6) and feed it back each session.**

### III.9 Curriculum and methodology (8 pts)
CEFR alignment: Busuu and Babbel (course-level), Duolingo (path-level), LingQ (input-level). Communicative/TBLT: Speak, Langua, Praktika conversations. Comprehensible input: LingQ, Memrise (native clips). Active recall / spaced repetition: LingQ, Memrise, Duolingo. **Deliberate, interleaved, progressive A0→C2 design is rare in AI-only products** — most general models will happily drill one point forever unless you impose sequencing. The strongest practical curriculum is hybrid: an app's CEFR spine + a general model generating drills *within* that spine. Marketing claims ("adaptive AI curriculum") should be treated as unproven unless the vendor shows mastery data.

### III.10 Reliability and factual accuracy (5 pts)
Claude and Gemini edge out ChatGPT on text accuracy in independent correction studies; DeepSeek's hallucination profile is the weakest of the frontier group. No system is safe for dialectal, legal, medical or exam content without verification. Voice transcripts are explicitly non-verbatim (ChatGPT) or model-generated (all Live systems) — never cite them as records of what you said.

---

## PART IV — GLOBAL LANGUAGE COVERAGE

Coverage is graded per system as **Verified / Partial / Experimental / Unsupported** for *teaching* (not just generation). The pattern is consistent: the top 5 languages (English, Spanish, French, German, Chinese) are taught well; the next 20 reasonably; beyond that, quality falls off a cliff — and voice support falls off first.

| Language | Best general model | Best dedicated app | Verdict |
|---|---|---|---|
| English | Gemini / ChatGPT / Claude | ELSA (pronunciation), Speak (speaking) | **Well served.** Pronunciation is the only specialism that exists. |
| Spanish, French, German, Italian, Portuguese | Gemini / ChatGPT | Duolingo, Speak, Busuu | **Well served.** Voice, curriculum and pronunciation feedback all available. |
| Russian, Persian, Arabic, Turkish, Hebrew | Gemini / ChatGPT (text strong; Arabic dialects partial) | Busuu (14), Babbel (limited) | Text teaching good; **dialect teaching partial** (MSA vs Levantine/Egyptian/Moroccan; Persian vs Dari). Voice: Gemini Live strongest. |
| Japanese, Korean, Chinese, Hindi, Urdu | Gemini / ChatGPT; **Qwen/DeepSeek for Chinese** | Speak, Duolingo, Busuu | Good for major varieties; **script variants (Simplified/Traditional, Hindi/Urdu script) need explicit prompting.** |
| Kurdish — Kurmanji (Latin) | Gemini / ChatGPT text: Partial | **Mazdek AI** (vendor claims) | Voice/transcription: **Experimental/Unsupported** in mainstream APIs as of Nov 2026. |
| Kurdish — Sorani (Arabic script) | Gemini / ChatGPT text: Partial | **Mazdek AI** (vendor claims) | Same. `ckb` not officially listed for Gemini Transcribe/Live as of Nov 2026 [VERIFIED forum request]. |
| Kurdish — Zazaki, Badini | Qwen (experimental) | Mazdek (vendor claim) | **Mostly UNKNOWN.** Treat all general-model output as draft. |
| Swahili, Amharic, Yoruba, Hausa | **Qwen** (best breadth) | Memrise (partial), Mango (library) | Text: Partial–Good. Voice teaching: **Unsupported/Experimental** in most general apps. |
| Georgian, Armenian, Pashto, Welsh, Irish | Gemini / ChatGPT text: Partial | Mango / Transparent Language (library) | **Low-resource reality:** generation works, teaching quality unproven. Local specialists and library courses outperform chatbots. |
| Indigenous / endangered (e.g., Māori, Quechua, Guarani) | Qwen (some), Llama (some) | Mango (70+), Memrise community | **Generation ≠ teaching.** No AI tutor was found that teaches these well. Human/community resources first. |

**Language-specific warnings**
- **Dialects are the blind spot.** Models default to standard varieties and often "correct" dialectal forms as errors. Always state variety + script + register in the prompt (e.g., "Sorani Kurdish, Arabic script, informal spoken register; do not correct dialectal forms").
- **Complex scripts** (Chinese characters, Arabic-script Sorani, Devanagari, Thai) need explicit script instructions; models silently switch scripts (Qwen Traditional→Simplified is documented).
- **Low-resource ≠ unteachable, but AI-only is risky.** For Amharic, Pashto, Georgian, Welsh, Irish: use Qwen/Gemini for generation, a dictionary/grammar book for truth, and human/community input for speech.
- **The Kurdish gap is the report's clearest case study.** Tens of millions of speakers; mainstream voice support lagging; a dedicated platform launched in 2026 to fill the gap with unverified claims. For Kurdish, the honest stack today is: general model (text, with heavy verification) + Mazdek (try, verify) + human/Kurdish media for speech. Do not trust any single system's Kurdish pronunciation feedback.


---

## PART V — EXPERIMENTAL BENCHMARK

### 5.0 Honesty statement

**This report did not run live experiments against paid ChatGPT/Gemini/Claude accounts, voice APIs, or app subscriptions.** No API keys, paid tiers, or human raters were available in this research environment. Consequently:

- Tests 1–8 below are specified as **reproducible protocols** with copy-ready prompts (§12), not as executed results.
- Scores in §6 are **expert estimates** triangulated from official documentation, independent studies and reviews found in web research. Confidence is marked per ranking.
- Where a *published* study directly measured a capability (grammar correction, ELSA pronunciation, supervised LLM tutoring), it is cited as such and distinguished from estimates.

Any report that claims live head-to-head voice testing without showing raw transcripts, audio files and rater scores should be treated as marketing. This one does not.

### 5.1 What the published evidence does show

| Finding | Source type | Implication |
|---|---|---|
| Frontier models ≥97% accurate on 39 narrow English grammar error tokens (GPT-5 100%) — but domain-aware prompting was decisive for terminology (4/18 → 17/18) | Independent study, 2026 [VERIFIED] | Grammar *correction* is largely solved for narrow cases; grammar *teaching* still needs prompt discipline. |
| ELSA Speech Analyzer: adequately accurate on segmental/intonation errors; over-corrects; misses context | APLX 2023, small n [VERIFIED] | Phoneme scoring works for English; human oversight still needed. |
| ELSA 12-week quasi-experiment (n=60): accuracy +2.67 vs +0.59 control; intonation +2.43 vs +0.52 | Longitudinal study [VERIFIED] | Sustained pronunciation gains, not just test-day effects. |
| ELSA 3-week study (n=105): segmental errors −13.3pp vs −4.1pp control, d=0.85 | Quasi-experiment [VERIFIED] | Effect concentrated in final/medial consonant omission; vowel contrasts improved less evenly. |
| Human-supervised LLM tutor (LearnLM/Eedi RCT, n=165): transfer 66.2% vs 60.7% human; hallucination 0.1% after review | RCT [VERIFIED] | History access + supervision, not model size, drives outcomes. |
| DeepSeek-V3 repeated factual queries: incorrect outputs across 10 trials, no uncertainty signal | 2025 study [VERIFIED] | Reasoning models can be confidently wrong; verification is mandatory. |
| Qwen 3 low-resource field tests: measurable Swahili/Indonesian gains over Qwen 2.5, but memory/latency costs on low-end hardware | Independent test, 2026 [PUBLISHED] | Open models are viable for low-resource text; not plug-and-play. |

### 5.2 The 8-test protocol (execute with §12 prompts)

Each test is run **identically** across systems, in fresh sessions, with the learner profile in §12.0. Record: raw output, time, corrections made, and a 0–10 rubric score per dimension. Two raters (or you + a native speaker) score blind where possible.

1. **Beginner teaching (A0):** teach past tense (or equivalent) from first principles. Rubric: accuracy, sequencing, examples, check-for-understanding, no premature complexity.
2. **Conversation:** 15-minute structured conversation (job interview / doctor / travel). Rubric: naturalness, adaptation to level, spontaneous questioning, correction quality, why-explanations.
3. **Error diagnosis:** fixed set of 20 errors (grammar, lexical, register, pronunciation-related descriptions). Rubric: detection rate, explanation quality, false corrections.
4. **Listening:** same 3 audio clips (native, fast, accented). Model transcribes, then quizzes *without* showing the transcript. Rubric: transcription accuracy, comprehension testing, weakness diagnosis.
5. **Pronunciation:** record 10 target words/minimal pairs. Rubric: phoneme identification, stress/intonation feedback, intelligibility vs native-likeness distinction. *General voice models are expected to fail this test — that is the finding.*
6. **Personalisation:** learner profile given; model designs a 4-week plan. Re-run after 2 weeks with error log. Rubric: CEFR fit, sequencing, review scheduling, memory of prior errors.
7. **Long-term teaching:** evidence audit only — does the system store, surface and act on history over ≥4 weeks? **No direct test possible without longitudinal access; mark UNKNOWN where undocumented.**
8. **Advanced proficiency (C1/C2):** idioms, academic writing, nuanced register, dialect discussion. Rubric: subtlety, factual accuracy, willingness to say "uncertain".

### 5.3 Adversarial evaluation (what breaks the winners)

- **Hallucinated grammar rules** appear even in frontier models on low-resource languages and dialectal forms; they state false rules confidently. Cross-check with a second model + reference grammar.
- **Pronunciation over-claiming:** voice models give confident-sounding feedback ("your accent is good") with no phonetic evidence. Only ELSA's scores are auditable.
- **Transcript ≠ record:** ChatGPT voice transcripts are non-verbatim; Gemini Live transcripts are model-generated. Never use them as evidence of what you said.
- **Memory theatre:** models often *say* "I'll remember that" and then do not retrieve it next session. Test retrieval explicitly (§12, Test 6).
- **Repetition loops:** without an imposed syllabus, models re-teach the same points and recycle the same example sentences.
- **English-dependence:** models explain in English, default to English examples, and code-switch into English when a language is weak (documented for DeepSeek-R1 and Qwen).
- **Hidden caps:** voice minutes, message limits, Premium-Plus-only features, and Duolingo's former Max exclusivity all punish assumptions. Check the tier, not the headline.

---

## PART VI — GLOBAL RANKINGS

**All scores are expert estimates (see §5.0). Confidence: Medium (category order), Low–Medium (gaps ≤5 points).** Weights as mandated. Full arithmetic in `reports/scoring.csv`.

### VI.1 Overall ranking (single system, all skills)

| Rank | System | Score /100 | Confidence | One-line verdict |
|---|---|---|---|---|
| 1= | **Gemini (3 Pro + Live)** | **79** | Medium | Broadest voice + transcription; weakest curriculum. |
| 1= | **ChatGPT (GPT-5.x + Live)** | **78** | Medium | Best conversational tutor surface; transcript caveat. |
| 3 | **Claude (Opus/Sonnet)** | **74** | Medium | Best text depth; voice is new and capped. |
| 4 | **Grok (Grok 4.x + voice 3.0)** | **69** | Low–Med | Fluent, cheap to enter; least pedagogical structure. |
| 5 | **Speak Premium Plus** | **67** | Medium | Best dedicated speaking course; narrow languages. |
| 6 | **LingQ Premium** | **65** | Medium | Best extensive input + vocabulary retention. |
| 7= | **Duolingo Super** | **64** | Medium | Best habit engine; shallow grammar/pronunciation. |
| 7= | **Busuu Premium Plus** | **64** | Low–Med | CEFR + community; AI features in 5 languages only. |
| 7= | **Babbel** | **64** | Medium | Best dedicated grammar teaching; 14 languages. |
| 7= | **Langua Unlimited** | **64** | Low–Med | Most natural calls; weak for A0. |
| 11 | **Talkpal Premium** | **59** | Low–Med | Breadth champion; shallow feedback. |
| 12 | **Praktika** | **58** | Low | Cheap avatars; thin pedagogy. |
| 13= | **Memrise Pro** | **55** | Medium | Cheap SRS + video; AI chat stiff. |
| 13= | **Qwen (open)** | **55** | Medium | Best low-resource text breadth; no voice tutor. |
| 15 | **DeepSeek (chat)** | **50** | Medium | Strong reasoner; text-only. |
| 16 | **ELSA Speak** | **50** | High (pronunciation only) | Best pronunciation, English-only — overall score misleading by design. |
| 17 | **Meta AI / Llama 4** | **44** | Medium | Self-host potential; not a consumer tutor. |

> **Reading the table honestly:** ELSA's 50 does not mean it is "bad" — it means a pronunciation-only tool cannot win an all-skills benchmark. Use the skill rankings (§7) for decisions, not this table alone.

### VI.2 Other rankings

| Ranking | Winner | Runner-up | Note |
|---|---|---|---|
| Best general-purpose model for teaching | **Gemini / ChatGPT (tie)** | Claude | Tie on voice breadth; Claude wins on text. |
| Best for speaking | **Gemini Live** | ChatGPT Live, then Speak | For practice discipline: Speak/Langua. |
| Best for listening | **Gemini (Live + Transcribe)** | LingQ | LingQ wins on pedagogy; Gemini on input quality. |
| Best for pronunciation | **ELSA Speak (English only)** | Speak / Langua (non-English) | No validated non-English phoneme scorer found. |
| Best for grammar | **Claude / GPT-5.x** | Babbel | Babbel for self-study courses; models for explanation. |
| Best for writing | **Claude** | ChatGPT / Gemini | Always require explanations, not rewrites. |
| Best for reading | **LingQ** | Claude / Gemini | LingQ for graded real texts; models for analysis. |
| Best for vocabulary & retention | **LingQ** | Memrise, then Speak PP | General models generate; only apps/SRS retain. |
| Best for advanced (C1/C2) | **Claude** | Gemini / ChatGPT | Nuance, register, academic writing. |
| Best for low-resource languages | **Qwen (text)** | Gemini (text) | Voice teaching: no winner. Kurdish: Mazdek (unverified). |
| Best for personalised long-term | **No winner** | Duolingo Super (habit) | No proven durable learner model. Use §11 hybrid + own log. |
| Best free solution | **Gemini Free / ChatGPT Free + Duolingo Free** | Qwen local | Free voice is capped but real; Duolingo free path is complete. |
| Best paid solution | **Gemini AI Pro $19.99** | ChatGPT Plus $20 | As generalists. Add ELSA/Speak only for their specialism. |
| Best combination | **§8 stack** | — | Beats any single system by design. |

---

## PART VII — INDIVIDUAL WINNERS

- **Speaking (conversation):** Gemini Live — 97 languages, native audio, extended thinking. *If your target is French/German/Japanese/Korean/Spanish/Hindi:* ChatGPT Live's region-specific voices + Study mode are arguably better. **Speak Premium Plus** is the best *course* for speaking habits.
- **Listening:** Gemini — transcription accuracy, accents, speed control, generative questioning. **LingQ** for turning listening into learning.
- **Pronunciation:** ELSA Speak (English). This is the report's only high-confidence, study-backed specialist verdict. For other languages, the winner is "human + native models + Speak/Langua feedback" — not an app.
- **Grammar:** Claude (explanation depth) with GPT-5.x a close second. **Babbel** if you want a self-contained course with grammar taught in English.
- **Writing:** Claude. Require it to correct *and explain*, and to ask you to repair before showing the fix (§12, Test 8).
- **Reading:** LingQ (extensive, graded, tap-to-learn) + Claude/Gemini for analysis of difficult texts.
- **Vocabulary & retention:** LingQ; Memrise for cheap SRS+video; **Anki (free) for anything you generate with a model** — it is the only transferable retention engine.
- **Advanced proficiency:** Claude for writing/nuance; Gemini/ChatGPT Live for advanced conversation. No dedicated app reaches C2 credibly.
- **Low-resource languages:** Qwen for text generation breadth; Mango/Transparent Language (library) for real courses; **Kurdish: Mazdek (experimental) + general-model text with verification**. Do not buy a "130 languages" app expecting teaching quality.
- **Personalised long-term:** No single winner. Duolingo Super provides the habit spine; a general model provides tutoring; **your own error log + Anki provides the memory**. The combination is the system.

---

## PART VIII — BEST AI COMBINATIONS

A single platform optimises one dimension (habit, voice, phonemes, breadth) and sacrifices the rest. Combinations win because the failure modes are *different*:

### The evidence-based stack (maximum capability)

| Role | System | Why (and its limit) |
|---|---|---|
| Conversation + grammar + writing tutor | **Gemini AI Pro** (or ChatGPT Plus) | Live conversation, explanation, document analysis. *Limit: no phoneme scoring, no SRS.* |
| Pronunciation (English) | **ELSA Speak** | Only validated phoneme assessment. *Limit: English only.* |
| Habit, CEFR spine, daily practice | **Duolingo Super** (or Busuu Premium Plus if community/CEFR certificates matter) | Path, streaks, Explain My Answer, Video Call. *Limit: shallow grammar, no phoneme scores.* |
| Extensive input + vocabulary retention | **LingQ Premium** (or Memrise) | Real texts, tap-to-learn, SRS. *Limit: hard for A0; content-dependent.* |
| Transferable memory | **Anki (free)** + §12 learner log | The only retention engine that survives switching apps. |
| Low-resource / Chinese depth | **Qwen (local/API)** | Breadth where Gemini/ChatGPT thin out. *Limit: no voice tutor.* |

**Cost:** ~$20 (Gemini Pro) + $80/yr (Duolingo Super) + $80/yr (ELSA) + $120/yr (LingQ) ≈ **$380/yr** — but each can be trialled alone; most learners need only 2–3 of these. The §11 configurations give cheaper paths.

### Why not "one app to rule them all"?

- **Duolingo + ELSA** covers habit + pronunciation but leaves grammar/writing explanation thin.
- **ChatGPT + Anki** covers tutoring + retention but leaves pronunciation and habit support to the learner.
- **Speak + Claude** covers speaking + writing but leaves listening breadth and low-resource languages uncovered.
The stack above is the only configuration found that covers all 11 benchmark categories with a *demonstrated* system in each.


---

## PART IX — COST AND ACCESSIBILITY

US prices as verified 22 Dec 2026. **Apps that do not publish price lists (Duolingo, Busuu, Memrise) price at checkout by country/device/promotion — the figures below are US storefront listings, not guarantees.**

| System | Free | Paid entry (US) | Hidden limits that matter |
|---|---|---|---|
| ChatGPT | Limited Live "Quip" | Plus $20/mo (trackers: $24 from Jun 2026 — conflict) | Voice: 3 hrs/rolling 24h (Go/Plus). Shared usage limits. |
| Gemini | Free Live + transcription | AI Pro $19.99/mo; Ultra $99.99+ | Compute-based limits refresh every 5 hrs, then weekly. |
| Claude | Voice (Haiku only) | Pro $20/mo ($17 annual listings) | Voice counts toward general limits; non-English beta. |
| Grok | Free voice (limited) | Plus $8; Premium $30; Super $100; Ultra $200 | Voice pool scales by tier; model access by tier. |
| DeepSeek | Free chat | API low-cost | No voice tutor to pay for. |
| Qwen | Free chat / local | API very low-cost | Local: hardware cost instead. |
| Duolingo | Full courses, ads | Super $79.99–$119.99/yr | Max retired Nov 2026; Video Call mobile-only, 6 languages. |
| Speak | Trial / preview only | Premium $83.99/yr; Plus $164.99/yr | Premium Plus needed for mistake-based review & Tutor Calls. |
| ELSA | Limited free | $19.99/mo; $71–$129.99/yr | English only; promo-dependent annual price. |
| Langua | 1 free conversation | $149.99–$199.99/yr | Communicate caps calls at 30 min/day. |
| Praktika | Limited (3 avatars) | $9.99/mo; $59.99–$139.99/yr | No certificates. |
| Talkpal | 10 min/day | $19.99/mo; $119.99/yr | Feedback depth < specialists. |
| Busuu | Limited + community | Premium ~$70/yr web; Premium Plus $139.99/yr | AI Conversations: 5 languages. Mistake Repair: iOS, 3 languages. |
| Babbel | First lesson only | $107.99/yr (all 14) | Only 4 courses to B2. |
| LingQ | 20 words / 5 imports | $119.99/yr | Hard for A0. |
| Memrise | Limited vocab | $61.99/yr | Cheapest annual Pro; AI chat quality poor. |
| Mango | **Free via library card** | Library-funded | Availability depends on your library. |
| Mazdek | Free tier (vendor) | Pro/Max (vendor) | Pricing NOT independently verified. |

**Accessibility notes:** Android is supported by all major apps listed; Duolingo Video Call requires Android 13+. Offline: Busuu Premium and Babbel support offline lessons; most AI voice features require connectivity. Privacy: voice data retention differs (ChatGPT stores voice audio 30 days per help centre; Claude deletes voice audio by default in Quick Write / dictation contexts) — verify in each app's current privacy settings before recording sensitive speech. DeepSeek's privacy policy collects uploaded files/chat history [VERIFIED] — avoid sensitive personal data. Regional pricing varies sharply (e.g., Duolingo Super ¥9,900/yr in Japan) — always compare your local checkout price.

---

## PART X — FINAL VERDICT

1. **Best overall AI language tutor:** **Gemini (Gemini 3 Pro + Live) — 79/100**, with **ChatGPT 78/100** statistically tied. Neither is a complete tutor; Gemini wins on voice breadth and transcription, ChatGPT on conversational tutor design. *Confidence: Medium.*
2. **Most intelligent general-purpose model for teaching languages:** **ChatGPT (GPT-5.x) and Gemini 3 Pro jointly** for conversation/grammar; **Claude Opus/Sonnet** is the most intelligent *text* teacher (grammar, writing, reading, C1/C2 nuance).
3. **Teaches most comprehensively (A0→C2):** **No single system.** The §8 combination is the only configuration that credibly spans all skills.
4. **Best for spoken interaction:** **Gemini Live** (breadth, latency, thinking); **ChatGPT Live** (region voices, Study mode) for its seven region-voice languages.
5. **Best for pronunciation:** **ELSA Speak — English only.** For other languages, no validated phoneme-level system exists; this is the field's largest gap.
6. **Best for long-term personalised learning:** **No winner.** Duolingo Super is the best habit spine; memory must be supplied externally (Anki + learner log). Do not buy "personalised AI" marketing without evidence of durable tracking.
7. **Strongest overall learning experience:** **Gemini or ChatGPT (tutor/conversation) + ELSA (English pronunciation) + Duolingo Super or LingQ (habit/input) + Anki (memory).** See §11 for free and balanced variants.

**What would change this verdict:** a vendor publishing (a) phoneme-level assessment for a non-English language with independent validation, (b) durable, auditable learner modelling over ≥3 months, or (c) a CEFR-complete A0→C2 curriculum with demonstrated transfer outcomes. None had done so as of 22 Dec 2026.

---

## PART XI — PRACTICAL RECOMMENDATIONS

### Configuration 1 — Best FREE learning configuration (~$0)

| Role | System | Notes |
|---|---|---|
| Speaking / conversation | **Gemini Free Live** (or ChatGPT Free Live) | Capped but real; use §12 prompts to force correction discipline. |
| Grammar / writing / reading | **Gemini Free / Claude Free** | Text depth is free-tier-usable; verify with a second model. |
| Habit + CEFR spine | **Duolingo Free** | Full courses; ads; no Video Call. |
| Vocabulary / retention | **Anki (free)** | Import model-generated decks; own the memory. |
| Listening | **LingQ Free** (20 words / 5 imports) + YouTube/podcasts | Import real content; quiz yourself without transcripts. |
| Low-resource text | **Qwen local / DeepSeek Free** | Especially Chinese, Swahili, Indonesian, Yoruba. |
| Kurdish | General-model text + **Mazdek free tier** (verify) | No free pronunciation system exists. |

*Honest limit: pronunciation feedback will be qualitative only. Budget one human/native-speaker check per month if possible.*

### Configuration 2 — Best BALANCED PAID configuration (~$140–$200/yr)

| Role | System | Notes |
|---|---|---|
| Conversation + grammar + writing | **Gemini AI Pro $19.99/mo** | One subscription covers tutor, Live and transcription. |
| Habit + spine | **Duolingo Super ~$80–$120/yr** | Video Call, Explain My Answer, no ads. |
| Vocabulary / retention | **Anki (free)** + Duolingo reviews | Keep memory transferable. |
| Pronunciation (English learners) | **ELSA annual ~$71–$100** (optional) | Add only if English pronunciation is the goal. |
| Pronunciation (other languages) | **Speak Premium $83.99/yr** (optional) | Only if target is one of Speak's 6 languages. |

*Total without optionals: ~$160–$360/yr depending on Duolingo checkout price. Most learners should start with Gemini Pro + Duolingo Super and add a specialist only when a specific weakness is diagnosed.*

### Configuration 3 — Best MAXIMUM-CAPABILITY configuration (~$450–$550/yr)

| Role | System | Notes |
|---|---|---|
| Conversation / grammar / writing / reading | **Gemini AI Pro** + **Claude Pro** (use Claude for C1/C2 writing and grammar nuance) | Two text minds, cross-check each other. |
| Pronunciation (English) | **ELSA Speak** | Validated phoneme assessment. |
| Speaking course | **Speak Premium Plus** | Mistake-based review + Tutor Calls (if target supported). |
| Habit / extensive input | **Duolingo Super** + **LingQ Premium** | Spine + real-text immersion. |
| Memory | **Anki** + §12 learner log (review weekly) | The system that makes it "long-term". |
| Low-resource / Chinese | **Qwen API/local** | Breadth where the big three thin out. |

*Use Claude as the "examiner" and Gemini/ChatGPT as the "tutor": generate practice with one, grade and challenge with the other. This cross-model check is the cheapest hallucination control available.*

---

## PART XII — REPRODUCIBLE TESTING TOOLKIT

### 12.0 Learner profile (use verbatim for every system)

> I am an adult A2 learner of [TARGET LANGUAGE — specify variety and script, e.g. "French (France), Latin script"]. My first language is [L1]. I study 30 minutes a day. My weaknesses so far: past tenses, prepositions, listening to fast speech. I want to reach B2 in 12 months. Teach me like a strict but encouraging tutor: correct me, explain why, and test me. Do not give me the answer before I try. Keep your own record of my errors and show me the 3 most frequent ones at the end of each session.

### 12.1 Test 1 — Beginner teaching

> Teach me the past tense in [TARGET] from zero. Assume I know no grammar. Use one idea at a time, 3 examples maximum, then ask me to form 2 sentences. If I get one wrong, explain the rule in one sentence and give me one more try. Do not introduce the future tense yet.

**Rubric:** accuracy (5), sequencing (3), examples (2). Fail if: introduces 3+ rules, gives answers without a try, or states a false rule.

### 12.2 Test 2 — Conversation (15 minutes, voice)

> Role-play a job interview in [TARGET] at my A2 level. Speak slowly, interrupt me gently when I use a word incorrectly, and after every 3 turns summarise: (1) what I said well, (2) one correction with the reason, (3) one new phrase to try. If I switch to English, bring me back with a hint, not the translation.

**Rubric:** naturalness, adaptation, spontaneous questions, correction quality, why-explanations.

### 12.3 Test 3 — Error diagnosis (fixed set — English example; adapt)

Feed these sentences and ask: *identify every error, correct it, and explain each correction in one sentence. Do not rewrite without explaining.*

1. "I have went to market yesterday." 2. "She don't likes coffee." 3. "The informations are usefull." 4. "I am agree with you." 5. "He asked me where do you live." 6. "It rains since Monday." 7. "I would like to buy a ticket to Paris yesterday." 8. "There is many people here." 9. "My brother is married with a teacher." 10. "I haven't seen him since two years."

**Expected findings:** frontier models catch 9–10; flag any false correction (e.g., treating "married with" as acceptable in some varieties — ask which variety the model assumes).

### 12.4 Test 4 — Listening (no-transcript rule)

> I will play you a 60-second [TARGET] recording. First, transcribe it. Second, hide the transcript and quiz me on what I heard (5 questions). Third, tell me which sounds/words were hardest and why. Do not let me see the transcript until after the quiz.

**Rubric:** transcription accuracy, quiz quality, weakness diagnosis. A system that shows the transcript first has failed the test by design.

### 12.5 Test 5 — Pronunciation (the decisive test)

Record yourself reading: *ship, sheep, think, this, bath, zoo, banana, water, light, right.* Then ask:

> Assess my pronunciation phoneme by phoneme. For each word: which phoneme(s) I got wrong, what it should sound like (IPA), and one drill. Distinguish "understandable but accented" from "not intelligible". If you cannot assess phonemes from audio, say so.

**Expected result:** voice models will usually fail or hedge. ELSA (English) passes. **Record the answer: a confident qualitative comment without phoneme evidence is a fail.**

### 12.6 Test 6 — Personalisation & memory

Week 1: use the §12.0 profile. After 5 sessions, ask: *"List my 5 most frequent errors with examples from my sessions."* Week 3: open a fresh session and ask the same. **If the model cannot retrieve the list without your log, it has no durable memory — supply your own log and feed it back each session.** (The §12.0 profile + a one-page error log in a notes app is the workaround that works.)

### 12.7 Test 7 — Long-term teaching (evidence audit)

Check, in order: (1) Does the product show a mastery/level map? (2) Does it reschedule items I failed? (3) Can I export my data? (4) Does it stop re-teaching mastered material? Score each Yes=2, Partial=1, No=0. Most general models score ≤3/8. Duolingo, LingQ, Busuu and Speak score higher inside their own content only.

### 12.8 Test 8 — Advanced proficiency (C1/C2)

> Correct and elevate this paragraph for academic writing in [TARGET]. Keep my meaning. Explain each change (register, collocation, hedging, idiom) in one line. Flag any expression that is technically correct but unnatural. If you are unsure about a cultural/idiomatic point, say "uncertain" instead of guessing.

**Rubric:** subtlety, accuracy, honesty about uncertainty. Cross-check idiom claims against a second model or a native dictionary.

### 12.9 The 10-minute rule

Before subscribing to anything, run Tests 1, 3 and 5 in a free session. If a system fails Test 5 and you are learning English, buy ELSA. If it fails Test 1 sequencing, use it only for practice, not for teaching. If it fails Test 3 on false corrections, do not let it grade your work unsupervised.

---

## APPENDIX A — METHOD, LIMITS AND QUALITY CONTROL

- **Research method:** web research (22 Dec 2026) prioritising official documentation and model cards, independent studies (RCTs, quasi-experiments), and independent pricing reviews. Vendor claims are labelled [PUBLISHED]; unverified claims are labelled [UNKNOWN / NOT VERIFIED] and never used as ranking evidence.
- **Model churn:** flagship names change monthly (GPT-5.2 → GPT-5.5-series in ChatGPT; Opus 4.5 → 5.6-series; Gemini 3.8 → 4 Live). Rankings are for *families and product surfaces*, not immutable model IDs. Re-check the current model name in-app before relying on a price or voice-language list.
- **No live experiments:** see §5.0. Scores are estimates; the toolkit exists so any learner can replace estimates with their own measurements.
- **Adversarial review performed:** checked Max retirement, voice-language lists (Claude 50, Gemini 97), pronunciation evidence quality (small-n studies noted), Kurdish support gaps, and conflicting prices (ChatGPT Plus $20 vs $24; Busuu web vs store). Conflicts are flagged in-text rather than silently resolved.
- **What this report does not do:** rank exam-prep products, claim CEFR certification equivalence, or guarantee outcomes. Language learning still requires regular human-like practice; AI accelerates feedback, it does not replace effort.

## APPENDIX B — PRINCIPAL SOURCES (as found in web research, Dec 2026)

OpenAI — *Introducing GPT-5.2* and GPT-5.2 System Card (MMLU-language table; 11 Dec 2025). OpenAI Help Centre — *ChatGPT Voice* (Live 1.2, plan allowances, non-verbatim transcripts). Anthropic — *Introducing Claude Opus 4.5* (24 Nov 2025); Claude Platform Docs — pricing/model lifecycle; Anthropic blog — voice/dictation expansion to 50/60 languages (17 Dec 2026). Google AI Studio — Gemini Developer API pricing (Live 97 languages; transcription 85–93 languages); Gemini 3.8 Live GA (15 Sep 2026); Gemini 4 Live (11 Dec 2026). xAI / SpaceXAI Docs — Voice overview & API pricing (grok-voice-3.0, $0.08/min). DeepSeek-V3.2 release notes; DeepSeek-R1 documentation. Alibaba — Qwen3 Technical Report (arXiv:2505.09388; 119 languages); Qwen3.5 (201 languages). Meta — Llama 4 Model Card (12 supported languages, 200-language pretraining). Duolingo Q3 2026 shareholder letter & Help Centre (Max sunset; Video Call languages). Speak / ELSA / Langua / Talkpal / Praktika / Busuu / Babbel / LingQ / Memrise — official help centres and US App Store listings (prices checked Nov–Dec 2026). Lau (APLX 2023) — ELSA Speech Analyzer accuracy. ELSA quasi-experiments: Saudi Arabia 12-week study (n=60, WJEL 2026); Vietnam 3-week study (n=105, TLT 2026); IREELL storytelling study (n=71, 2025). Eedi/LearnLM RCT (n=165, reported Dec 2025). Independent ESP grammar-correction study (6 frontier models, 2026). Google AI Developers Forum — Kurdish (ckb) Live/Transcribe feature requests (Apr & Nov 2026). Kurdistan24 — Mazdek AI launch report (26 Sep 2026; vendor claims). Hesa Nizar (2025), *IREELL* 3(2), 159–174.

*End of report. Verification date: 22 December 2026. Scores are expert estimates — run Part XII before paying for anything.*
