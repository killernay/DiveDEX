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
card.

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

## Install

A skill is just a folder with a `SKILL.md` in it. Every harness below uses the same
convention — only the destination differs.

```bash
git clone https://github.com/killernay/DiveDEX.git && cd DiveDEX
```

| Harness | Where it goes |
|---|---|
| **Claude Code** / **Claude Desktop** | `cp -r divedex ~/.claude/skills/` |
| **Claude Cowork** | `cp -r divedex ~/.claude/skills/` — or upload `divedex.zip` via **Customize → Skills** |
| **Codex CLI** | `cp -r divedex ~/.codex/skills/` |
| **OpenClaw** | `cp -r divedex ~/.openclaw/skills/` |
| **Hermes** | `cp -r divedex ~/.hermes/skills/` |
| **Anything else** | Point your agent at `divedex/SKILL.md` and tell it to follow it |

Use `.claude/skills/`, `.codex/skills/` etc. inside a project instead of `~` to scope it
to one repo. Then just type `/divedex`.

### Subagents (optional, Claude Code / Cowork)

Phases 2–4 are independent, so they can run in parallel as subagents instead of in
sequence:

```bash
cp divedex/agents/divedex-*.md ~/.claude/agents/
```

The research agents are locked to `WebSearch, WebFetch` — **they cannot guess, only look
things up.** That restriction is the point, not an implementation detail.

**This is a speed-up, not a requirement.** Every harness runs the same four phases
inline and produces the same card. Skip this if your harness has no subagents.

### PDF

`build_pdf.py` renders the filled card to a self-contained A4 PDF — photo embedded as
base64, so it works offline and prints cleanly. Tested in Claude Code and Claude Cowork.

```bash
cd divedex/assets
python3 -m venv venv && ./venv/bin/pip install -r requirements.txt
./venv/bin/python -m playwright install chromium     # ~150 MB, one time
./venv/bin/python build_pdf.py card.html photo.jpg out.pdf
```

The venv matters: modern Python installs reject a bare `pip install` (PEP 668).

**No Chromium, no Python, or a harness that won't run it?** Open the filled card HTML in
any browser and print to PDF (<kbd>Cmd</kbd>+<kbd>P</kbd>). Same card, nothing installed.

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
    ├── build_pdf.py            # optional HTML → PDF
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
