# anystack

A Claude Code plugin that builds a software product of any stack — web, mobile, API, CLI —
from a plain-language idea, one vertical slice at a time, with tests, live verification in the
running app and independent review before each slice is signed.

*Las instrucciones del plugin están en español; habla con cada persona en su idioma.*
*The plugin's own instructions are written in Spanish; it talks to each person in their language.*

## Install

```
/plugin install anystack --marketplace slopezrap/plugin-software-anystack
```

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
6. **`/anystack:build-loop <n>`** builds a wave of up to *n* units: it writes and cross-checks
   each unit's acceptance criteria, then runs **`/anystack:build-unit`** for each one — code
   and tests layer by layer, the full suite, a live test of the real app, review by agents that
   did not write the code, at most two rounds of fixes, and a signed commit. It ends with
   **`/anystack:higiene`** and a summary, and asks the person before pushing anything
   irreversible.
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
    (`rm -rf` and variants). It reads the command and exits; it sends nothing.
  - `SessionStart` and `PreCompact` run `session-start.sh` and `pre-compact.sh`: if the
    project has an `AHORA.md` cursor, they print it with a short note so a resumed session
    follows the cursor instead of memory. Without `AHORA.md` they print nothing.
- **Installs, only in `/anystack:arranque` and only for products with screens:**
  `npx skills@1.10.1 install -a claude-code` (restores the design skills pinned in
  `skills-lock.json`, from GitHub) and `npx impeccable@4.13.2 install --project --no-hooks -y`.
  Both write into the product's `.claude/`.
- **MCP servers in the product's `.mcp.json` template:** `chrome-devtools-mcp@1.15.0` and
  `@agent360/browser-mcp@1.33.0` (via `npx`) to drive the app in a browser, and `dart
  mcp-server` for Flutter. Remove the ones you do not want before running.
- **While building**, it runs the product's own commands (install, test, build, lint, dev
  server…) as declared in `obra/stack.md`, commits to the product's git repository, and pushes
  to the product's own remote at the end of a wave.
- The plugin itself sends no telemetry. The product template sets
  `IMPECCABLE_NO_TELEMETRY=1`.

## Permissions and safety

anystack is designed for long unattended runs. Whatever permission mode you choose, the
product's `.claude/settings.json` template denies destructive git commands (`git add -A`,
`--amend`, force pushes, history rewrites, `reset --hard`, `clean -fd`…) and the plugin's hook
blocks `rm -rf`. Review those rules before you rely on them, and run it in a repository you
can afford to lose.

## Requirements and cost

- Claude Code with plugins, git, and Node.js for `npx`. The stack of the product is up to you.
- It is thorough and therefore slow and costly: in a real trial, about one to two hours and
  around US$40 of usage per unit. Use `/anystack:build-loop <n>` with a small *n*.

## Status

Version 0.2.0. Tested end to end on a real product (blueprint, design, three waves, blocks and
unblocks, product audits, a rule change rebuilt in a bounded way).

## License

anystack is source-available, not open source. It is licensed under the
[PolyForm Strict License 1.0.0](LICENSE): you may use it for noncommercial purposes —
personal study, research, experiments, hobby projects, and use by charities, schools, public
research and government institutions — but not to change it, build on it or redistribute it.
The files it copies or writes into your project are yours, for any purpose (see the
additional permission at the end of `LICENSE`). For commercial use or anything else, contact
the author: Sergio López Rapado <s.lopezrap@gmail.com>.
