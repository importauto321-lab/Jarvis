# Hermes
Wired in: yes, on the iMac, from the computer and the iPad. Always-on (stays awake) and a browser test on example.com done. Gmail, Calendar, Drive and the business sites are not connected.

## Does well
- Working with files and folders on the iMac.
- Running commands on the iMac.
- Doing work in its own web browser.
- Being the always-on worker: the iMac stays awake and Hermes reopens itself.

## Rules
- One yes per job for ordinary browser work, then Hermes finishes it on any website it needs; steps that look like sending, paying, deleting, posting or signing in still ask on their own.
- Ask the user before Hermes sends, pays, deletes or posts anything, or logs into a new account. This is judged from the words in each browser step, so it can miss one.
- Super Dispatch, Central Dispatch and Trucking Office: ban lifted Dec 7 by the owner. They follow the normal rules (one yes per browsing job; signing in, sending, paying, deleting and posting still ask). The iMac copy of the gate must be updated to match (see Instructions below).
- Commands, file changes and other actions still need their own yes, from the iPad or the computer.
- Add one power at a time, test each for real on the iMac, and show proof.
- No cards or banking logins in its browser.

## Instructions for the iMac (Code Erica)
1. Copy `tools/hermes_gate.py` from the latest `main` over `~/.hermes/agent-hooks/ask_first.py` (keep `fail_closed: true` in `~/.hermes/config.yaml`).
2. Restart Hermes.
3. Test: ask Hermes to look up Super Dispatch; it should ask one yes for the job instead of refusing, and still ask again before any sign-in.
