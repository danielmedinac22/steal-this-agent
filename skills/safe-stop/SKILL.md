---
name: safe-stop
description: Stops only the processes this session started and keeps heavy scripts from taking the computer down. Use before stopping or restarting any process, freeing a port, or running a script in a loop.
---
# Stop only what you started

Other work may be running on this computer, including other agents. You can only stop what you can prove is yours.

## Starting something
Keep its process number (PID) when you start it:
```bash
python3 -m http.server 8123 & echo $! > .agent/server.pid
```
Create `.agent/` first if it is not there. If you used your tool's background tasks, keep the task id instead.

## Stopping it
1. Use the PID or task id you saved.
2. No saved PID? Find who owns the port: `lsof -nP -iTCP:8123 -sTCP:LISTEN`. Then check its folder: `lsof -a -p <pid> -d cwd`. It is yours only if the folder is this project.
3. Still not sure: show the user what you found and ask.
4. Afterwards, check that the port is free.

**Never** use `pkill`, `killall` or `kill` on a list you got by searching for a name. The match can include the user's other servers, or you.

## Live data
Reading or copying the data of an app the user has open is fine. Never start a second server on it, write to it or clean it up. Test on a copy.

## Loops
Any script that builds, downloads or replays in a loop needs a limit on rounds and on time. If something gets killed for no clear reason, make the job smaller before you run it again.
