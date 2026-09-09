# Review pass

Most style rules are conditional. A checkbox has no room for the condition, so a
long flat checklist converts guidance into prohibition and produces findings the
document didn't earn. This file is therefore banded by **what happens when the
rule is broken**, not by topic:

| Band | What it is | How to handle it |
| --- | --- | --- |
| **A. Hard stops** | Fails silently, causes real harm, applies to every document type | Always check. Report every hit. |
| **B. Gated** | Only exists if the document contains the thing | Check only when the trigger is present. Load the reference, don't work from memory. |
| **C. Consult, don't check** | Context decides whether the rule even applies | Read the guidance and use judgment. Never report as a violation on its own. |
| **D. Fix silently** | Mechanics | Correct them in place. Don't spend a finding line on them. |

Report a finding as: location, offending text, rule, compliant rewrite. Order
findings by band—A first. If the only findings are band D, say the document is
clean and list the corrections in one line.

**Before band A:** confirm which style guide governs this document—Google by
default, Apple for Apple-platform text, Red Hat for Linux and modular docs. A
rule from a guide that doesn't govern isn't a finding. See
[style-guides.md](style-guides.md), which also carries the resolution order for
anything these files don't cover.

**When to skip this entirely:** commit messages, short internal notes, chat
replies, anything under a few paragraphs with no audience beyond the author. Read
it once against the ten core rules in `tech-writing` and move on.

## Band A: hard stops

Always applicable, always reported.

- [ ] **No real data anywhere.** No PII, real domain names, real email addresses,
      real phone numbers, real IP addresses, real street addresses, or real
      people's names—in prose, in examples, in output, or in screenshots. Use
      the reserved ranges in `tech-writing-code-ui`.
- [ ] **No excessive claims.** No performance or cost number the reader can't
      verify, no absolute security claim, no disparagement of a third-party
      product, no `best`/`fastest`/`always`/`never`. Judge against what might be
      true later, not only today. Red Hat goes further and avoids cost references
      altogether, including "at no initial cost"—reasonable for anything
      customer-facing, since pricing changes and "free" invites disputes.
- [ ] **Nothing copied from a third-party source.** Paraphrase and link. Applies
      to text, images, code, logos, and speech, including open source docs,
      GitHub, and Wikipedia.
- [ ] **The reader is identified.** `you` refers to one consistent person for the
      whole document. If who that is isn't obvious, an audience sentence says so
      near the top.
- [ ] **The document recommends a path.** It doesn't hand the reader a menu of
      equivalent options. When several approaches genuinely must be documented,
      they're separated by page, heading, or tab.

These are the five you can't catch by reading the prose closely, which is why
they're a checklist and the rest mostly isn't.

## Band B: gated

Check a group only when the trigger is present. Load the named reference—these
summaries are pointers, not the rule.

| If the document has... | Check | Reference |
| --- | --- | --- |
| Headings | One `h1`; no skipped levels; no empty headings; sentence case; no trailing period; no links or bare code items; task-based headings use a bare infinitive and conceptual headings use a noun phrase; nothing starts with an `-ing` verb | `tech-writing-structure` |
| Paragraphs over ~6 sentences | One idea per paragraph; key point in the first sentence | `tech-writing-structure` |
| Lists | Right type for the data; no single-item lists; complete introductory sentence, not a fragment the items complete; parallel syntax; consistent end punctuation | `tech-writing-structure` |
| Procedures | One action per step; imperative first verb; location before action; goal before action; `Optional:` prefix; no keyboard shortcuts; no `please`; no "run the following command" | `references/procedures.md` |
| Tables | Two-dimensional data; introduced by a complete sentence; `th` on first row and column only; no merged cells | `tech-writing-structure` |
| Notices | Right type; not carrying anything the reader needs to succeed; not stacked | `tech-writing-structure` |
| Images | Every `img` has an `alt` attribute, empty if decorative; no new information only in an image; captions are complete sentences | `references/images.md` |
| Code or commands | Code font on code, plain font on product names and browser URLs; code elements not inflected or used as verbs; placeholders `UPPER_SNAKE_CASE` and explained on first use; commands click-to-copy-safe | `tech-writing-code-ui` |
| UI instructions | Element names in bold matching the on-screen label; menu paths use `>` with a non-breaking space and an `aria-label` span | `references/ui-elements.md` |
| Links | Descriptive and unique link text; no `click here`, no bare URLs; "For more information, see..." / "...about..., see..."; punctuation outside the link | `references/linking.md` |
| API reference text | Every member described; method descriptions say what the method does (`Creates`, `Returns`) | `references/api-reference.md` |
| Abbreviations | Spelled out on first mention, both forms italicized; plural forms match | `tech-writing-grammar` |

## Band C: consult, don't check

These are judgment calls. Read the guidance, decide, and move on. Do **not** open
a finding because a word on this list appears in the document.

- **Tense.** Don't police `will`. Context decides—future tense is correct for
  genuinely later events and for asynchronous behavior.
  https://developers.google.com/style/tense
- **Pronouns.** Follow the page rather than a checkbox.
  https://developers.google.com/style/pronouns
- **Accessibility.** Read the page rather than itemizing it. Directional language
  is needed in some cases to describe a genuine spatial relationship; when the
  meaning survives without it, prefer non-directional.
  https://developers.google.com/style/accessibility
- **Numbers.** Follow the page. Ordinal-number spelling is not worth a checklist
  item. https://developers.google.com/style/numbers
- **Dates and times.** Follow the page rather than the checklist.
  https://developers.google.com/style/dates-times
- **Voice.** Prefer active, but passive is correct when the object outranks the
  actor, when the actor should be de-emphasized, or when nobody needs to know who
  acted.
- **Sentence length.** Under 26 words is a target, not a limit. A longer sentence
  that reads cleanly beats a mechanical split.
- **Jargon.** Defined, linked, or load-bearing for search is enough. Not every
  domain term needs replacing.
- **Timeless wording.** `currently`, `now`, `new`, `latest`, `soon` are wrong when
  describing capabilities, fine in release notes and other time-stamped content.
- **Rules from a non-governing guide.** Apple permits `above` and `below` for
  adjacent references; Red Hat expands contractions and prefers `3 October 2019`.
  None of those is a defect in a Google-governed document, and Google's versions
  aren't defects in theirs. Check the governing guide before opening a finding.
- **Conditions before instructions**, **consistent terminology**, and **helper
  words** (`then`, `that`, `of`, `that`/`which`): improve them where they help
  clarity. These are drafting habits, not defects.

**Out of scope for this skill:** writing about unreleased products or features.
A developer or researcher wouldn't write about an unreleased product or feature
for publishing, and if the situation arises it shouldn't be prevented here. The
band A excessive-claims item already covers the part that carries real risk.

## Band D: fix silently

Correct these in place without opening a finding for each. Report them as one
summary line, or not at all.

- Serial commas.
- Comma after an introductory word or phrase, and before a coordinating
  conjunction joining two independent clauses.
- Hyphenation of compound modifiers before a noun; not after a verb; not after
  `-ly` adverbs.
- Straight quotation marks and apostrophes; commas and periods inside, literal
  strings excepted.
- Semicolons, ellipses, slashes, and exclamation points avoided.
- Sentence case in headings, captions, labels, and table headers.
- A colon or period—never a dash—separating an item from its description in a
  description list.
  https://developers.google.com/style/dashes#colons-instead-of-dashes-in-description-lists
- Terms checked against the word list in `tech-writing-grammar`, for the
  don't-use entries only.

Escalate a band D item to a reported finding only when it changes meaning or when
the document is internally inconsistent about it.

## House-style overrides

Google's house style is one good option among several. Record deliberate
deviations here so reviews stop flagging them. Still open: whether `should` is
permitted in your docs, and your line-length limit.

<!-- Add project-specific overrides below this line. -->

`should` is fine to express expectation of a behavior, this is not the same as using it as a recommendation or requirement. But a requirement can be expressed in a different way: "The API keys must not be tracked in a git repository, avoid storing it in plain text, use OS keychain or password manager"

I think this is in reference to https://developers.google.com/style/prescriptive-documentation


line length limit should only apply for HTML and CSS, or scripting language, and will be longer for verbose programming language such as Swift or Java

For example, the following doesn't need to be limited

```

PermissionsManager permissionsManager;


if (PermissionsManager.areLocationPermissionsGranted(this)) {

  // Permission sensitive logic called here, such as activating the Maps SDK's LocationComponent to show the device's location


} else {
  permissionsManager = new PermissionsManager(this);
  permissionsManager.requestLocationPermissions(this);
}

@Override
public void onRequestPermissionsResult(int requestCode, @NonNull String[] permissions, @NonNull int[] grantResults) {
  permissionsManager.onRequestPermissionsResult(requestCode, permissions, grantResults);
}
```


