# Bridge fix (waiting for Code Erica on the iMac)

Status: NOT DONE. Kaysha will be at the iMac Dec 8 morning. Code Erica on the iMac: read this at the start of the session (`/catchup` does), then
do JOB 1 and JOB 2 below in order, showing D or Kaysha what you find at each step. D does not want emails or texts for this.

## JOB 1. Fix the helper
The Bridge helper on this iMac fails every job with:
`[Errno 2] No such file or directory: '/Users/shestepnstyle/Library/Application Support/Claude/claude-code/2.1.331/5864df22ce05/claude.app/Contents/MacOS/claude'`
The Claude app probably updated and moved that program, and the helper still has the old path saved.
1. Find the newest claude program under `~/Library/Application Support/Claude/claude-code/` (or run `which claude`). Show the path.
2. Find where the helper saves the old path (its script, settings file, or LaunchAgent in `~/Library/LaunchAgents`). Show the file.
3. Make the helper find the newest claude program on its own each time. If that is too complicated, put in the new path.
4. Restart the helper.
5. Test with a Bridge job: "Bridge test only, reply with: Bridge test received". Report if it worked.

## JOB 2. Outbox so the iMac can leave messages for people (only after Job 1 works)
1. A separate outbox for each person: D, Kaysha, Nicole. Each person's own Bridge address has its own list. Never mix them.
2. "Leave Kaysha a message: ..." puts the message in Kaysha's list only. Same for Nicole and D.
3. When that person's Erica checks the Bridge, she gets the waiting messages and tells the person. Mark them delivered.
4. Keep the last 10 delivered messages per person so her Erica can read them again if one is missed.
5. No emails and no texts. Just the Bridge.
6. Test: leave a message for D, then check it from D's Voice Erica.
If the Bridge cannot do any part of this, say exactly which part and why. Do not guess.

## Always
Do not print or change any secret addresses or passwords. Do not touch anything else.
Also on the list (from workers/hermes.md): update the Hermes gate from main and restart Hermes.
