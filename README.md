# 🤿 DiveDex

**You surfaced. You saw *something*. You want the real answer — not a confident guess.**

DiveDex is a free [Agent Skill](https://code.claude.com/docs/en/skills) that turns
*"ตัวอะไรวะ"* into a printable species card backed by authoritative registers —
accepted scientific name, where it lives, how to ID it, what it's confused with, and a
license-clean photo.

Works on any AI harness that reads `SKILL.md`. Bring your own tokens.

<p align="center">
  <img src="docs/card-preview.png" width="560" alt="DiveDex species card for Trapania scurra">
</p>

<p align="center">
  <a href="https://github.com/killernay/DiveDEX/releases/latest/download/divedex.zip">
    <img src="https://img.shields.io/badge/⬇%20Download-divedex.zip-17878f?style=for-the-badge" alt="Download divedex.zip">
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/licence-MIT-0c3d46?style=for-the-badge" alt="MIT licence">
  </a>
</p>

<p align="center">
  <i>Upload it to Claude → type <code>/divedex</code>. <a href="#install--about-a-minute">Install ↓</a></i>
</p>

---

## Where this came from

Tulamben, Bali. A bunch of us diving together, and after every dive the same argument:
*"เมื่อกี้ตัวอะไร?"* Somebody would ask an AI, and the AI would cheerfully invent a
species name that didn't exist. Confident. Wrong. Useless.

So I taught it to look things up instead of remembering. That turned into this skill,
and I'm giving it away.

No budget. No committee. No procurement process. Just a skill file — take it.

## The one rule

> **AI proposes, the register confirms.**

Never assert taxonomy from memory. A name recalled from training is a *lead to verify*,
not an answer. Every range, depth, and locality claim comes from WoRMS / FishBase /
GBIF / OBIS / iNaturalist — or it doesn't go on the card.

**And the register has a blind spot: it confirms the name is real, never that it's your
animal.** Recall a wrong species, look it up, and the register still says "valid name."
So a photo ID has to clear two more checks before it's called: the **discriminator** —
the one feature that separates it from its nearest lookalike, actually visible in your
shot — and **you**. If it hangs on a feature the photo can't settle, the skill asks you
about your animal in plain terms (*how big? separate lobes or one flap?*) instead of
guessing. "Not sure" is a fine answer; it ships the genus card.

If it can only get to genus, it **says genus**. An honest *"Trapania sp., one of these
three"* beats a wrong species every single time.

## What it handles

- 🌊 **Saltwater** — reef fish, nudibranchs, coral, shrimp, crabs, echinoderms
- 🏞️ **Freshwater** — river, lake, and paddy fish and inverts
- 🔬 **Macro / muck critters** — the tiny cryptic stuff you nearly swam past
- 🐌 **Nudibranchs get a specialist path** — thousands of near-identical species and a
  pile of legitimately undescribed `sp.` animals, so they route through their own
  reference module and source stack

## Usage

```
/divedex Trapania scurra
/divedex tapania scurra              ← misspelled? it catches it
/divedex ทากทะเลสีม่วง หนวดฟ้า เจอที่ Tulamben 18 เมตร
/divedex <attach your photo>
/divedex ปลาอะไรในแม่น้ำโขง ตัวแบนๆ มีหนวด
```

Then it runs four phases — **Taxonomy → Location → Detail → Images** — and hands you a
card as an **image** you can drop straight into the group chat. Want one for the wall?
Ask for a PDF and you get a printable A4 field-guide card instead.

### Your photo or a borrowed one

- **Attach your own photo** → that's the card photo, credited to you. It won't go
  hunting for a stranger's slug when you have your own animal.
- **No photo** → it finds a **license-clean** one (Creative Commons / Wikimedia /
  register) and credits the photographer properly. Never a random copyrighted Google
  result. If it can't find a clean one, it ships the card with an empty frame and says
  so — an empty frame beats a stolen one.

### Language

**Defaults to English** — not a preference, it's just cheaper in tokens, and you're the
one paying. Thai burns noticeably more.

**Want another language? Just ask, any language:**

```
/divedex Trapania scurra — ตอบเป็นภาษาไทย
/divedex Amphiprion ocellaris in Japanese
```

Scientific names, authorities, and AphiaIDs stay untranslated — those are identifiers,
not prose.

### 🇹🇭 The Thailand badge

Every card carries a Thailand status: `Recorded` / `Likely` / `No record` — set from
**actual records only**. It will not upgrade `Likely` to `Recorded` to make you feel
good. Diving elsewhere? Ask for your country and it swaps the badge.

## Install — about a minute

### ⬇️ [**Download divedex.zip**](https://github.com/killernay/DiveDEX/releases/latest/download/divedex.zip)

Then, in **Claude Desktop / Claude web / Cowork**:

1. Click **Customize** in the sidebar → **Skills** tab
2. Click **+** → **Upload a skill** → pick `divedex.zip`
3. Type `/divedex` and go diving

That's the whole thing. No terminal, no git, no Python.

> **One-time setup:** turn on **Settings → Capabilities → Code execution**. That's what
> lets Claude build the card. If `/divedex` runs but no card comes out, this is why.

### Updating to a new version

**Delete the old one first.** Claude has no replace-in-place for custom skills, so
uploading a new zip on top of an old install can leave you with two DiveDex skills — and
`/divedex` may keep running the old one, which looks exactly like the update not working.

1. **Customize → Skills** → click DiveDex → toggle off → **"..."** → **Delete** → confirm
2. Upload the new `divedex.zip`

On terminal harnesses: `rm -rf ~/.claude/skills/divedex/` (or `.codex`/`.openclaw`/
`.hermes`), unzip the new one, then start a fresh session.

<details>
<summary><b>Terminal harnesses</b> — Claude Code, Codex, OpenClaw, Hermes (click to expand)</summary>

<br>

A skill is just a folder with a `SKILL.md` in it. Same folder everywhere — only the
destination changes.

```bash
git clone https://github.com/killernay/DiveDEX.git && cd DiveDEX
```

| Harness | Where it goes |
|---|---|
| **Claude Code** / **Claude Desktop** | `cp -r divedex ~/.claude/skills/` |
| **Codex CLI** | `cp -r divedex ~/.codex/skills/` |
| **OpenClaw** | `cp -r divedex ~/.openclaw/skills/` |
| **Hermes** | `cp -r divedex ~/.hermes/skills/` |
| **Anything else** | Point your agent at `divedex/SKILL.md` and tell it to follow it |

Swap `~/.claude/skills/` for `.claude/skills/` inside a project to scope it to one repo.

**Subagents (optional, Claude Code / Cowork).** Phases 2–4 are independent, so they can
run in parallel instead of in sequence:

```bash
cp divedex/agents/divedex-*.md ~/.claude/agents/
```

The research agents are locked to `WebSearch, WebFetch` — **they cannot guess, only look
things up.** That restriction is the point, not an implementation detail. This is a
speed-up, not a requirement: every harness runs the same four phases inline and produces
the same card.

**Rendering the card yourself (optional).** `build_card.py` renders the filled card with
the photo embedded as base64, so it works offline and survives forwarding.

```bash
cd divedex/assets
python3 -m venv venv && ./venv/bin/pip install -r requirements.txt
./venv/bin/python -m playwright install chromium     # ~150 MB, one time

./venv/bin/python build_card.py card.html photo.jpg out.png    # image (default)
./venv/bin/python build_card.py card.html photo.jpg out.pdf    # A4 page, for printing
```

The venv matters: modern Python installs reject a bare `pip install` (PEP 668). No
Chromium or no Python? Open the card HTML in any browser — screenshot it, or print to PDF
(<kbd>Cmd</kbd>+<kbd>P</kbd>). Same card, nothing installed.

</details>

## What's in the box

```
divedex/
├── SKILL.md                    # the skill — orchestration + the rules that don't bend
├── references/
│   ├── sources.md              # the register stack + query order, marine & freshwater
│   └── nudibranch.md           # sea-slug specialist module
├── agents/                     # 4 subagent definitions (Claude Code / Cowork)
│   ├── divedex-taxonomy.md     #   phase 1 — the gate. runs first, alone
│   ├── divedex-location.md     #   phase 2 ─┐
│   ├── divedex-detail.md       #   phase 3  ├─ parallel
│   └── divedex-images.md       #   phase 4 ─┘
└── assets/
    ├── species-card.html       # card template + a filled worked example
    ├── build_card.py           # optional HTML → PNG (default) or PDF
    └── requirements.txt
```

## Known limits

- **One photo slot.** Genus-level IDs with a lookalike photo have nowhere to put the
  second image.
- **Thailand is the default badge** because that's who this was built for. Ask for
  another country and it swaps.
- **Some things can't be ID'd from a photo.** Certain nudibranchs need radula
  dissection. The skill will tell you that rather than fake a split.

## Credits

Skill by [@killernay](https://x.com/killernay). Born at Tulamben.

Registers that do the actual work: [WoRMS](https://marinespecies.org) ·
[FishBase](https://fishbase.org) · [MolluscaBase](https://molluscabase.org) ·
[GBIF](https://gbif.org) · [OBIS](https://obis.org) ·
[iNaturalist](https://inaturalist.org) · [Sea Slug Forum](http://seaslugforum.net)

## License

[MIT](LICENSE) — take it, fork it, use it, no attribution required.

The bundled demo photo (`trapania_scurra_picton_ccby.jpg`) is **© Bernard Picton, CC BY**,
via iNaturalist — redistributed here under that licence with attribution intact. It is
not covered by the MIT licence; keep the credit if you reuse it.

---

*Slow down. Look at the sponge. The good stuff is small.*
