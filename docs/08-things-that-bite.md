# How-to guide: things that bite on these machines

**Reader.** A session working on the owner's desk (Windows, Git Bash, MSYS2) or in a cloud
container. After reading, the session knows the machine's known traps and the one way round each.

**Status.** A how-to guide, current. It held rules' place in WORKING.md, section 8, until
2026-11-08; moved here because a rule file holds rules only. Whoever is bitten by something new
adds it here, with the day.

- **Windows: `python`, not `python3`;** no `logger`, no `pkill`. A test that needs one fakes it
  or skips and says so.
- **`open()` always with an encoding.** Without one, Python on Windows reads the Windows code
  page, and files that hold other scripts come out wrong.
- **A leaked test server.** A server that errors in its fixture stays on its port, and later
  tests talk to it and hang. Before a run, stop whatever listens there by its PID (`netstat
  -ano`). Never a forced shutdown of every python process. Run a suspicious test alone, under `timeout 60`.
- **Backslashes in a heredoc.** The Bash tool halves backslashes inside a quoted heredoc. Write
  any file with a doubled backslash or `\n` in it with the editor, not `cat <<'EOF'`. A long
  heredoc can also fail to parse; write the text to a file and run a script that reads it.
- **Git inside a hook, from a worktree.** Git hands the hook its `GIT_DIR`. A `git init` that
  inherits it sets `core.bare = true` in the shared `.git/config`, and every checkout stops
  working. A test that runs git takes the `GIT_*` variables out first. The repair is
  `git --git-dir=<main checkout>/.git config core.bare false`.
- **A worktree's hook.** A worktree's `config.worktree` may point `core.hooksPath` at the main
  checkout's `.githooks`, so a commit there runs main's hook, not the branch's. Use
  `git -c core.hooksPath=.githooks commit`.
- **MSYS2 from Git Bash** (for g++ and cppcheck): call it only with a clean environment, or its
  forks fail (two MSYS runtimes):
  `env -i PATH=/c/msys64/usr/bin SYSTEMROOT="$SYSTEMROOT" MSYSTEM=MSYS /c/msys64/usr/bin/bash.exe --noprofile --norc -c "cd '$PWD' && <command>"`.
- **Seeing a page**: headless Edge renders one faithfully:
  `"/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu --hide-scrollbars --virtual-time-budget=6000 --window-size=390,844 --screenshot=out.png <url>`.
  To compare before and after, `git archive` each version into its own folder and serve each.
  The real device beats any render.
- **Plain git has no credentials for the worker.** Clone, fetch, ls-remote and push all go
  through the org's helper (`G-credential-helper`); plain git pops a Windows credential prompt
  at the owner. When the key does not answer, the worker prints an approval code, which the
  session relays word for word (`G-push`).
- **Line endings.** A checkout on the desk turns LF into CRLF unless the repo has
  `.gitattributes` with `* text=auto eol=lf` (`K-text`); a test that compares bytes across
  machines must survive it until every repo has the file.
- **PATH on the desk.** Several `python` and `ykman` entries sit on PATH; a tool is resolved by
  its full path (`K-text`), never by the first match.
- **A formatter that is not installed on this desk** blocks a commit through the pre-commit
  hook; the lint script says which tool, and the session installs it, never skips the linter.
- **The key from a session.** `ykman` run from a session fails with "Failed to write to the
  YubiKey" after about 15 seconds even when the owner is ready to touch (Oct 23, Oct 26, Nov 5);
  the cause is unknown, so do not call it a missed touch. The org's push then prints its approval
  code (`G-push`). The owner's own approve step is the everyday way in on this desk.
