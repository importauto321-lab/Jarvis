# Jarvis — project memory

Read this first in every new session. It sums up earlier sessions so the user doesn't have to repeat themselves.

## The user

- Calls the assistant (Claude, in these chats) **Erica**. Answer to that name.
- Runs a car import business (Import Auto; uses a TMS for loads; has looked at Retell AI for voice calls).
- Uses Jarvis mostly on an **iPad in Safari**. Not a programmer: give plain, numbered steps, not code talk.
- **Wants to save money.** Gemini stays on the free plan. Suggest costs only with a rough number, and prefer free options.
- Wants to conserve their Claude usage: keep replies short, batch work, and don't ask avoidable questions.
- Their Claude app can't show the secure credential form (it only offers Deny). Don't send it; if a key is needed,
  point them to the environment's settings in a web browser (claude.ai/code → environment **Jarvis** → Edit → Network secrets).

## What Jarvis is

- **Web Jarvis** (`docs/`, served by GitHub Pages at importauto321-lab.github.io/Jarvis). The main product.
  - `docs/app.js` is the whole app; `docs/index.html` holds the page, CSP and Settings; `docs/privacy.html` the privacy policy.
  - Claude (`claude-opus-5-5`, effort low, server-side fallbacks) answers anything the built-in skills don't.
    The system prompt changes mid-conversation (memory, tools), so requests set thinking `block_binding` to `drop_block`
    (beta `thinking-binding-controls-2026-08-01`); without it a replayed thinking block is a 400.
  - Client tools (in `GOOGLE_TOOLS`, which also holds non-Google tools): Gmail and Calendar (after Connect Google),
    `write_text_message`, `start_phone_call`, `get_weather` (Open-Meteo, no key), `get_my_location` / `find_nearby`
    (only with Settings → Use my location; BigDataCloud names the city; Apple Maps link; with location on, every 3 h the
    next question carries a note asking for a weather heads-up with a what-to-wear tip, which the user asked for), `watch_youtube_video` (Gemini), `save_memory` / `update_memory` / `delete_memory`.
  - Server tool: Anthropic web search (`web_search_20260209`), limited to youtube.com, max 3 uses; only offered with a Gemini key.
    The tool loop resumes `pause_turn`.
  - **Memory** lives in localStorage (`jarvis.memory`) and is appended to the system prompt; Settings → Memory lists it.
  - **Hearing:** with a Gemini key, the circle records (MediaRecorder + loudness meter; stops after 2.5 s of quiet), converts to 16 kHz WAV, and Gemini
    transcribes (`HEARING_MODELS`, lite model first, thinking off, 15 s per model, one retry). If Gemini fails, Safari's own
    SpeechRecognition is used for 10 minutes. Without a key, Safari's SpeechRecognition (a fresh recognizer per tap).
  - **Gemini calls** go through `geminiGenerate()`: it first asks Google which Flash models the key can use (`geminiModelNames`,
    once per visit; the fixed lists are only a backup), retries busy models, then falls back across them; errors are
    `GeminiError` with a `kind` and a `detail` saying what each model returned.
  - **Voice:** with a Gemini key and Settings → Voice engine = Gemini (default), `speak()` sends the answer to a Gemini
    Flash TTS model (found by `geminiModelNames`, voice from `GEMINI_VOICES`, default Algieba), wraps the PCM as WAV and
    plays it on one reused `<audio>` element unlocked by silence on every tap (`unlockGeminiAudio`); any failure or a 429
    (after every TTS model 429s, rests 3 min) goes to `backupSpeak()`: by default the answer stays on screen (the user doesn't want
    voices switching mid-conversation); Settings can allow `speakApple()`. CSP `media-src blob:`.
- **Computer Jarvis** (`jarvis/`, Python, `python -m jarvis`). Same idea, simpler: skills, Claude with a tool loop,
  YouTube via `GEMINI_API_KEY`. Tests: `python -m pytest`.

## iPad Safari lessons (don't undo these)

- Start the microphone inside the tap. Never reuse a SpeechRecognition object; use timers so the circle can't stay red.
- Speech only plays if the page spoke during a tap: every tap says a silent word first (`unlockSpeech`).
- Opening the mic with echo cancellation, or leaving an AudioContext open, keeps the iPad in quiet "phone call" mode.
  Record with echoCancellation off, close the AudioContext after each recording, decode with OfflineAudioContext,
  and set `navigator.audioSession.type` to "playback" before speaking.
- Safari caches hard: scripts are linked with `?v=N`. **Bump "Page version N" and every `?v=N` in `docs/index.html` on each web change**,
  so the user can confirm they have the new version.

## Spending freeze (Nov 19)

The user said: spend no money right now; get everything ready, then connect it at the house. Do not buy or start paid things
(OpenAI credit, Twilio/Retell, paid plans). Free first. Everything stays draft-only. The Jarvis page's briefing uses a small
amount of Anthropic API credit per use; the Python briefing (`python -m boss daily`) costs nothing.

## The team and Erica Bridge (as of Dec 6)

- **Two Ericas.** *Erica voice* is the Claude app on a phone or iPad (talks out loud). *Code Erica* is Claude Code: one on the home iMac
  (has the saved TruckingOffice, Central Dispatch and Super Dispatch logins, does the real work) and the cloud sessions like this one
  (cannot reach the iMac and cannot make or see Bridge addresses).
- **Erica Bridge** is the private link between them: a custom connector with `send_to_code`, `check_code`, `reply_to_code`.
  Each person adds it to their OWN Claude account with their OWN secret address (works like a password; never in chat, docs or the repo).
- **People:** D (Derek, the owner; "the man behind the business"), Kaysha (D's daughter; runs the hotshot side; spelled Kaysha, the voice may say Keisha,
  the Jarvis pages say Keisha), Nicole (runs TG3 Trucking). **Dec 7, D's decision:** Kaysha and Nicole each have FULL access to do everything in the
  business she runs, no limits, no need to ask D first. Their yes is final (money, deletes, bookings, public posts included). Do not send them to D for
  permission. Software limits in the code (draft-only, load boards off) are separate and stay until D says otherwise.
- **Each person is separate:** own email, own Claude account, own session, own Bridge address. Never mix their sessions, logins or data.
  Nicole's own email may be a TG3 Trucking address; keep Import Auto and TG3 information apart.
- **Plans:** Nicole and Kaysha are on the FREE Claude plan, which allows one custom connector free; Erica Bridge uses that one slot.
  So their Ericas have no other connectors (no Gmail, Drive or Calendar) and free-plan usage limits. Revisit a paid plan only after the spending freeze and
  after we see how it goes (D's call).
- **Status:** D and Kaysha are hooked to the iMac. Nicole is the last one (steps in the Drive doc "Nicole Bridge setup ... (v2, own accounts)").
  The Nicole Jarvis page is NOT the plan.
- **What is on the iMac (agents, schedules, what can send or call):** `workers/imac.md`. Never delete files or folders on the iMac by the name "Jarvis"; `Jarvis-proof/` and the `com.jarvis.*` items keep it running.
- **Where notes live (titles only; open them with the Drive or Claude Docs connectors):** the Claude doc "Business Agent Status and Shared Notes";
  Drive docs "Team To-Do and Notes (D, Kaysha, Nicole) v2", "Erica Bridge setup - walk me through it (v2)",
  "DRAFT - What Erica can do for you (Kaysha and Nicole)", "Nicole Bridge setup ... (v2, own accounts)", "Agent Playbooks", sheet "Weekly Truck Tracker".
  Docs titled "OLD - ignore" are out of date.
- Hermes (on the iMac): the ban on Super Dispatch, Central Dispatch and Trucking Office was lifted by D on Dec 7 (repo gate changed; the iMac copy must be updated by Code Erica, see `workers/hermes.md`). Sign-ins, sending, paying, deleting and posting still ask.

## Catch up first

**Exception, to keep the Bridge fast (Dec 14):** a job that arrives through Erica Bridge (from Voice Erica, D, Kaysha or Nicole) is a quick request.
Do NOT run `/catchup` for it. Answer or do the job right away, reading only the one or two files it needs. Run `/catchup` for a Bridge job only
if the job says "catch up" or the job is long project work. Every full catch-up reads many files and docs, and that is what made Bridge answers slow.
For every other session (a person typing in a chat), do this automatically at the start, before the first answer, without being asked and without
making the user re-explain.
Run the `/catchup` command (`.claude/commands/catchup.md`). Other sessions change `main`, the shared doc and the Drive docs,
so this checkout is often behind. The user should never have to go over the whole conversation again.

## Erica Rules (shared with Voice Erica)

Voice Erica (Claude app) cannot see this repo. The shared Claude doc "Business Agent Status and Shared Notes" has an **ERICA RULES** section at the top
that both Ericas read first. At the start of every session, read it (`/catchup` does). When the user repeats or corrects something, add a one-line
lesson to that section's "Lessons learned" the same day (general wording, no keys or customer names). Lessons from `/improve` that apply to both
Ericas go there too. If the user says "run the check", do the `/improve` steps.

## Twice-a-week check

Run `/improve` about twice a week (or when things keep repeating). It reads recent sessions and notes for repeated mistakes, skills worth
making and tasks to automate, then asks the user which to do. Free; no plugin. Never change notes without the user's OK.

## How we work

- One branch per change, from the latest `origin/main`; open a PR and merge it (the user has asked for changes to go live).
- Test web changes in headless Chromium with Playwright before pushing: fake Claude/Gemini with `page.route`, a fake mic with
  `--use-fake-device-for-media-stream --use-file-for-fake-audio-capture=<wav>`, and fake `speechSynthesis` / SpeechRecognition.
  Say plainly that real iPad behavior can't be tested here.
- Update `docs/privacy.html` and `README.md` whenever what Jarvis stores or sends changes.
- The cloud environment **Jarvis** exists for this repo; it has no keys saved.

## Plans the user liked (not built yet)

The full plan the user agreed on is in `PLAN.md`. Show it to them when they ask about "the big plan".

1. Morning briefing: email, calendar and urgent items, every day (likely needs Anthropic Managed Agents scheduled deployments).
2. Move Jarvis's brain to Managed Agents, so it works when the iPad is off; the iPad page becomes the voice and screen.
3. Business tools: loads in the TMS, customer follow-ups, invoices.
4. Prompt caching to cut Claude costs (rough heavy-use estimate was $300–500/month without it; normal use $40–100).

The user wants to test that Jarvis talks and hears reliably before building more, then review these plans together.

## Instructions for the AI workers

Before asking for a worker to be wired in or changed, use its saved list in `workers/` and hand over one complete message (`python3 tools/brief.py <name>`, checked with `--check`). When the user mentions a new ability, add it to that file.
