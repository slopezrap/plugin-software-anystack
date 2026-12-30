# MaSer anystack

A Claude Code plugin that builds a software product of any stack — web, mobile, API, CLI —
from a plain-language idea, one vertical slice at a time, with tests, live verification in the
running app and independent review before each slice is signed.

*Las instrucciones del plugin están en español; habla con cada persona en su idioma.*
*The plugin's own instructions are written in Spanish; it talks to each person in their language.*

## Install

```
/plugin install anystack --marketplace slopezrap/plugin-software-anystack
```

or, from a terminal: `claude plugin install anystack --marketplace slopezrap/plugin-software-anystack`.

Then, in an empty git repository, run `/anystack:arranque`.

## How it works

1. **`/anystack:arranque`** prepares an empty repository: product `CLAUDE.md`, rules,
   permission rules, MCP servers and a blank blueprint (copied from the plugin's templates).
2. **`/anystack:blueprint`** turns the idea, in the words of whoever wants it, into a blueprint:
   `PRODUCT.md`, `DECISIONS.md` and three zones — `comun/`, `compartido/`, `unidades/`.
3. **`/anystack:audit-blueprint`** checks that nothing of the original idea is lost and that
   every rule reaches a unit that proves it.
4. **`/anystack:init-build`** asks the person to approve `PRODUCT.md`, fixes the project's
   commands in `obra/stack.md` and shows the irreversible decisions.
5. **`/anystack:design-ref`** designs or redesigns screens; the person approves them screen by
   screen, and each one becomes a standalone HTML mockup in `design/screens/`.
6. **`/anystack:build-loop <n>`** builds a wave of up to *n* units —three, in autonomous mode, if you
   do not say how many—: it writes and cross-checks each unit's acceptance criteria, then runs **`/anystack:build-unit`** for each one — code
   and tests layer by layer, the full suite, a live test of the real app, review by agents that
   did not write the code, at most two rounds of fixes, and a signed commit. It ends with
   **`/anystack:higiene`** and a summary, and pushes — with `Modo: con pausas`, it first asks
   the person about anything irreversible.

   **Autonomous by default.** Unless a person writes `Modo: con pausas` in `obra/stack.md`,
   no skill stops to ask: each one picks the option it would recommend,
   records it in `DECISIONS.md` as the agent's own judgement (never as the person's, and
   never as an approval), lists it under «Elegido sin preguntar» in the summary, and goes on.
   Credentials, accounts and payments still block their unit; a red suite or CI still stops.
7. **`/anystack:audit-product`** checks the whole product across units, live.
8. **`/anystack:new-unit`**, **`/anystack:reslice`**, **`/anystack:retro`** and
   **`/anystack:status`** add to the blueprint, reconcile a changed blueprint with what is
   built, review how the build went, and say where things stand.

State lives in files, not in the conversation: a cursor (`AHORA.md`), each unit's
`evidence/<ID>/result.txt` and git history. A session that is cut or compacted resumes from
them.

## What it runs, sends and fetches

- **Hooks** (all in `hooks/`):
  - `PreToolUse` on Bash runs `block-rm.sh`, which denies recursive forced removals
    (`rm -rf` and variants, also behind `sudo`, `xargs`, `find -exec`, `bash -c` or a full path).
    It reads the command with `python3` and exits; it sends nothing. It cannot see what a script
    or a variable will expand to, and without `python3` it lets every command through.
  - `SessionStart` runs `session-start.sh`: if the project has an `AHORA.md` cursor, it prints
    it with a short note, so a resumed session follows the cursor instead of memory. In a
    folder that Google Drive for desktop syncs, it also says what Drive brought back.
    `PreCompact` runs `pre-compact.sh`, which prints only a note asking the compaction summary
    to keep the cursor's wave, phase and step. Without a cursor, and outside Drive, neither prints
    anything; nor do they in a subagent.
- **Installs, only in `/anystack:arranque` and only for products with screens:**
  - `npx skills@latest install -a claude-code` restores the design skills listed in
    `skills-lock.json`, from GitHub, at their current upstream version (the lock holds content
    hashes, not commits).
  - `npx impeccable@latest install --project --no-hooks -y` installs Impeccable's skills, and
    downloads its native program from GitHub into `~/.impeccable/`, outside the project; it
    also registers a native-messaging host (`style.impeccable.browser`) in the
    `NativeMessagingHosts` folders of Chrome, Chromium, Edge and Brave, so Impeccable's browser
    extension can start that program.
  - Both write into the product's `.claude/`, and a duplicate tree in `.agents/` that the
    product's `.gitignore` ignores. What they install keeps its own license.
- **Browsers and MCP servers**, from the product's `.mcp.json` template (remove what you do not
  want before restarting after `/anystack:arranque`):
  - `@agent360/browser-mcp@latest` (via `npx`), in every product: it drives your own Chrome,
    signed in to your sites, through an extension you install.
  - `dart mcp-server`, in every product, for Flutter apps.
  - `@playwright/mcp@latest` (via `npx`), in every product: a browser Playwright drives.
  - `chrome-devtools-mcp@latest` (via `npx`), in every product: a temporary browser
    profile on each run, with its usage statistics and its CrUX lookups turned off.
  - It also verifies with Claude in Chrome, the Chrome extension, when you turn it on.
  - Those four are the only servers it installs, always unpinned; a product that already has a
    `.mcp.json` gets the ones it lacks, and a version that an earlier template pinned on any of
    them goes back to `@latest`. Claude Code asks you to approve them the first time.
  - `/anystack:arranque` denies, in the product's `.claude/settings.local.json`, any other server
    it finds in your session, except three it leaves on: Claude in Chrome, `claude-artifacts` and
    `plugin:claude-for-nonprofits:gmail`. Neither these nor the four above are ever denied, and
    one that an earlier run denied is taken out.
- **Impeccable's detector:** for products with a web, when Impeccable is installed, live tests,
  `/anystack:design-ref` and `/anystack:audit-product` run it; it opens its own browser on the
  app's pages, and reads the mockups' HTML without one.
- **Claude Design:** `/anystack:design-ref` sends screens to Claude Design (the Design artifact type
  on claude.ai, private until you share it) only if the person chooses it as the designer. On Team
  and Enterprise plans, an owner turns that type on in the Artifacts settings.
- **A third-party plugin:** the template's `.claude/settings.json` adds the
  `GoogleChrome/modern-web-guidance` marketplace and enables its plugin; `/anystack:init-build`
  turns the plugin off for products without a web, and `/anystack:arranque` gives you the
  command that installs it.
- **Your Claude Code history:** `/anystack:retro` reads this project's folder under `projects/` in
  every Claude Code configuration folder on the machine (`~/.claude` and any `~/.claude-*`, one per
  account) — its memory and the session `.jsonl` files — and commits quotes of what
  the person wrote into `evidence/RETRO-*/result.txt`, which goes to the product's remote with
  the next push.
- **Status line:** the template's `.claude/settings.json` sets one that shows in your terminal the
  account's email, what is left of the 5-hour and weekly limits, and the context in use. It needs
  `jq`, reads the email from Claude Code's own `.claude.json`, and sends nothing.
- **While building**, it runs the product's own commands (install, test, build, lint, dev
  server…) as declared in `obra/stack.md`, commits to the product's git repository, and pushes
  to the product's own remote at the end of a wave.
- **Telemetry:** the plugin itself sends none. The template's `.claude/settings.json` sets
  `IMPECCABLE_NO_TELEMETRY=1` for the product's sessions, and `chrome-devtools-mcp` starts with its
  own turned off. It does not set `DO_NOT_TRACK`, which would also turn off Claude Code features
  such as `/ship`; set it yourself if you want every tool silent. The two installs that
  `/anystack:arranque` runs come before that file is loaded, and may send their own install
  telemetry.

## Permissions and safety

anystack is designed for long unattended runs. After `/anystack:arranque` it asks you to restart
Claude Code with `claude --dangerously-skip-permissions`; the product's `CLAUDE.md` says why. In
that mode Claude Code asks almost nothing. Beyond its own guard for system folders and your home,
two things still hold: the product's `.claude/settings.json` template denies destructive git
commands (`git add -A`, `--amend`, force pushes, `rebase`, `reset --hard`, `clean -fd`…), and the
plugin's hook blocks `rm -rf`. Review those rules before you rely on them, and run it in a
repository you can afford to lose.

## Requirements and cost

- Claude Code with plugins, git, `python3` (for the `rm -rf` guard and the blueprint checker), and Node.js for `npx`. The stack of the product is up to you.
- It is thorough and therefore slow and costly: in a real trial, about one to two hours and
  around US$40 of usage per unit. Use `/anystack:build-loop <n>` with a small *n*.

## Status

Tested end to end on a real product (blueprint, design, three waves, blocks and unblocks,
product audits, a rule change rebuilt in a bounded way).

It has no version number on purpose: every commit on `main` is an update, and
`claude plugin update anystack@anystack-marketplace` brings it.

## License

anystack is source-available, not open source. It is licensed under the
[PolyForm Strict License 1.0.0](LICENSE): you may use it for noncommercial purposes —
personal study, research, experiments, hobby projects, and use by charities, schools, public
research and government institutions — but not to change it, build on it or redistribute it.
If you use it for a permitted purpose, you, and whoever receives the project from you, may
use, change and distribute the files it copies or writes into that project, as part of that
project, but not apart from it or as a kit for other projects, and a license you put on the
project gives no more than that for these files; the product's own code, tests, designs and
evidence are not limited, and files from third parties keep their own licenses (see the end of
`LICENSE`). For commercial use or anything else, contact the author: Sergio
López Rapado <s.lopezrap@gmail.com>.
