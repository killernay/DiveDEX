# Data sources — the authoritative stack

Query in the order listed. The register wins over any blog. If two authoritative
sources disagree, surface the conflict; don't pick silently.

## Route by water first

The register depends on where the animal lives. Get this wrong and you'll "fail" to
find a perfectly good name.

- **Marine** → WoRMS is the backbone.
- **Freshwater** → WoRMS will not have it. Use FishBase (fish) / GBIF (everything else).
- **Brackish / diadromous** (gobies, archerfish, scats, mangrove jack, bull sharks) →
  check both; report which register the accepted name came from.

## Master register — marine life

- **WoRMS** — World Register of Marine Species, `marinespecies.org`. The accepted-name
  backbone for *every marine* taxon. Final word on accepted name + author + the
  `accepted / unaccepted-synonym` status. Records carry an **AphiaID** — capture it.
- **Marine-only by design.** A freshwater species having no WoRMS record is expected,
  not a red flag. Don't read absence as a bad name.

## Master register — freshwater & everything else

- **GBIF** (`gbif.org`) — the Global Biodiversity Information Facility backbone taxonomy
  covers freshwater and terrestrial life. The fallback register when WoRMS doesn't apply.
  Records carry a **usageKey / taxonKey** — capture it the way you'd capture an AphiaID.
- **ITIS** (`itis.gov`) — useful cross-check, strongest on North American taxa.

## By group

**Fish — marine AND freshwater**
- **FishBase** (`fishbase.org`) — the one register that spans both. Distribution, depth,
  size, ecology, images. Start here for any fish.
- **Eschmeyer's Catalog of Fishes** (`researcharchive.calacademy.org`) — the taxonomic
  authority for fish names. Go here when FishBase and WoRMS disagree, or when the name
  is recent/contested.
- Marine fish: cross-check the accepted name against WoRMS. Freshwater fish: FishBase +
  Eschmeyer are the authority — there is no WoRMS record to check.

**Molluscs / sea slugs / nudibranchs**
- **MolluscaBase** — the mollusc feeder DB into WoRMS; richer taxonomic notes.
- Then the sea-slug specialist trio (see `nudibranch.md`): Sea Slug Forum,
  nudibranch.org, seaslug.world / philippine-sea-slugs.com.

**Corals, crustaceans, echinoderms, everything else marine**
- WoRMS for the name; then the family/group's own database if one exists.

**Freshwater inverts, shrimp, snails, plants**
- GBIF for the name; then the group's specialist DB if one exists.

## Occurrence — "where has it actually been seen"

- **OBIS** (`obis.org`) — marine occurrence records, good for range maps.
  **Marine only** — do not reach for it on a freshwater animal.
- **GBIF** (`gbif.org`) — broader biodiversity occurrence, marine *and* freshwater.
  The occurrence DB for anything OBIS won't cover.
- **iNaturalist** — real diver/photographer/angler sightings, all waters.
  **Research-grade only** for ID weight; casual observations are leads, not proof.
  Good for a region check: filter observations by country/area only when the user asks
  about a specific place.

## Description papers

When a species is recent or contested, the **original description paper** (linked from
the WoRMS/FishBase record) is the ground truth for diagnostic features and type
locality — e.g. Gosliner & Fahey 2008 for the *Trapania* revision.

## Rule of thumb

Register → specialist DB → occurrence DB → dive blogs (last, for corroboration only).
A pretty photo on a dive-resort site is not a taxonomic authority.

## Rejected: reverse image search / Lens (don't re-propose)

Evaluated and turned down. Reasons recorded so it isn't relitigated:

- **No free keyless image→species API exists.** iNaturalist's CV endpoint (`score_image`)
  is gated — staff: *"not publicly available… fee-based access"* for a select few — and
  the full classifier is deliberately private. Google retired classic reverse image search
  in Feb 2025 and Lens has no public API. Cloud Vision `WEB_DETECTION` needs a billed GCP
  key. Pl@ntNet is plants-only, keyed, and forbids shipping one key to many users. DiveDex
  is free and keyless, so all of it is out.
- **It would worsen our exact error.** Macro dive photography **normalizes apparent
  size** — a 5 mm *Costasiella* and a 50 mm *Plakobranchus* both fill the frame — so
  scale, the cleanest discriminator, is invisible to *any* image-only matcher. Visual
  similarity ranks colour, texture, and shape: precisely the axis these two converge on.
  It doesn't merely share the blind spot, it has no morphology model at all.
- **It launders the error through a plausible source.** A match returns the *caption*
  next to the nearest-looking pixels (Pinterest, aquarium blogs, stock photos) — a corpus
  where this confusion is already rampant. That's a new unsourced confidence channel: the
  original bug wearing a citation.

**What beats it costs zero API calls:** a sourced discriminator scored against the frame,
plus one question to the diver about what the frame can't hold. The person who was
actually there outranks any pixel matcher on size, host, and behaviour.
