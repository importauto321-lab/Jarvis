# What is on the iMac (as told by Code Erica on the iMac, Dec 17)

Names and plain lines only. No secrets, addresses or keys. "Sheet" means a written instruction file that only runs when a Claude session reads it.
Scheduled means set up, not proven running. Refresh this list by asking the iMac Code Erica over the Bridge (read-only).

## DO NOT DELETE ON THE iMAC
- `~/Desktop/Jarvis-proof/` holds the agent sheets (despite the name).
- `com.jarvis.keepawake` and `com.jarvis.startup` keep the iMac awake and reopen Tailscale and Hermes. Deleting "Jarvis" files by name would break them.
- `~/Erica-Bridge/` and `com.erica.bridge`, `com.erica.tunnel`: the Bridge itself.

## Sheets (in Jarvis-proof/agents)
1 Safety agent (1a driver, 1b logbook, 1c safety queue): look only. 2 Load finder: finds and ranks loads, cannot book or bid.
3 Paperwork and money agent: flags unbilled and unpaid loads. 4 Paperwork entry: enters rate cons, attaches BOLs in TruckingOffice; can add, not send/pay/delete.
5 Car hauling specialist: car rules. 6 Job boss: hands slow jobs to helpers (sheet only). 7 Maintenance agent: truck checks and service log; writes the log and TruckingOffice.
8 Morning run (3-agent brief), paperwork log, briefs folder, worker lists in this repo.

## Always running
Bridge server (com.erica.bridge; runs up to 3 jobs at once, calls and texts on their own line, per-person outboxes), private link (com.erica.tunnel),
Claude app reopener (com.erica.claudeapp), keep-awake x3 (com.jarvis.keepawake, local.stayawake, caffeinate), com.jarvis.startup (Tailscale + Hermes every 10 min),
Hermes with the ask-first gate (matches tools/hermes_gate.py, Dec 17; Dec 7 lift confirmed). Erica-Helpers (run when called): TruckingOffice check, paperwork match, weather, routes, video, rate-con signer (signs only).

## Scheduled
Thank-you drafts 7:10 PM daily; customers-weekly Sun 5 PM; truck-available drafts Mon/Thu 7:30 AM (all Gmail drafts only).
truckcheck9, 9 AM: reads truck check and CAN SEND AN EMAIL (the only one that can). daily-truck-check 9 AM: look only.
code-erica-email-watch hourly 7a-9p (still asks before anything outward); work-email-reply-watch every 2 h (stars mail for Kaysha/Nicole, does not send);
daily-email-tidy 6 PM (archives ads, never deletes or sends); daily-brief-for-d, morning-team-brief, nightly-ceo-brief (look only); erica-self-check Mon/Thu (notes only);
paperwork-worker 3x a day (adds and attaches, nothing outward).
CAN PLACE CALLS: kaysha-8am-brief (one-time; needs D's yes if still set) and watch-for-bland-reply (hourly, calls D after a Bland reply).
ram-weekly-target-check (Wed/Fri $6,000 check): should be OFF after D's Dec 15 no-goals rule; NOT verified.

Hermes cron/kanban: no saved jobs.
