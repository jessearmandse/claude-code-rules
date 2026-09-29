---
name: tech-writing-structure
description: Structure and format technical documentation so readers can scan it: headings and page titles, paragraphs, lists, tables, procedures, prerequisites, notes and warnings, cross-references and anchors, figures and alt text, and formatting for numbers, dates, times, currency, and units. Companion to the tech-writing skill.
license: MIT
metadata:
  source: Google developer documentation style guide (https://developers.google.com/style)
  retrieved: 2026-08-19
---

# Document Structure and Formatting

How a page is organized and how its parts are formatted. For voice and tone see
`tech-writing`; for punctuation see `tech-writing-grammar`; for code, UI, and
naming see `tech-writing-code-ui`.

## Headings and titles

Sentence case, no trailing period, descriptive and unique.

**Phrasing depends on the content type:**

| Content type | Form | Recommended | Not recommended |
| --- | --- | --- | --- |
| Task | Bare infinitive (base-form verb) | Create an instance | Creating an instance |
| Concept | Noun phrase, not starting with `-ing` | Migration to AWS | Migrating to AWS |
| Optional section | `Optional:` prefix | Optional: Customize your alias | Customize your alias (optional) |

Mixing task and conceptual headings in one document is fine—phrase each
according to its own section.

Avoid an `-ing` form as the first word of any heading: those forms translate
inconsistently and eat characters in constrained spaces. `Billing` and `Pricing`
are acceptable when there's no alternative, and an `-ing` form later in the
heading is fine ("Introduction to Amazon Redshift monitoring").

**Rules:**

- One unique `h1` per page, used once.
- Don't repeat the page title verbatim in a section heading. Page "Create and
  start VM instances" gets sections "Create a VM" and "Start a VM".
- Keep punctuation simple. Complicated punctuation means the heading needs
  rewriting.
- Limit abbreviations to the more commonly known form of a word. You can define
  an abbreviation in a heading, but consider whether the extra length pays for
  itself. For SEO, use the more prominent form of a term in headings.
- No numbers to indicate sequence—rely on hierarchy and order.
- Avoid code items in headings. If you must, add a descriptive noun beside the
  code-font item.
- No links in headings—readers mistake them for heading styling.
- Never use a heading level for visual styling; use CSS. Never skip a level.
  Never leave a heading with no content under it.
- Articles and contractions follow the same rules as body text: "Create **a** VM
  instance", not "Create VM instance".
- **Keep headings to roughly 3-11 words**, about 60-75 characters. Shorter than
  three words rarely says enough for a reader to know what's in the section;
  longer gets truncated in search results. (Red Hat's rule; Google doesn't
  specify a length, and it's good practice either way.)
- **Avoid generic headings**—`Introduction`, `About`, `Overview`,
  `Architecture` alone. Use the specific subject: "Architecture of hosted control
  planes", not "Architecture". Don't open a concept heading with
  `Understanding`.
- Focus the heading on the reader's job and outcome, not on the product's
  internals.

**Capitalization caveat.** Sentence case is the rule under Google and Red Hat.
Apple leaves the choice between sentence-style and title-style to the writing
team, except for UI text. If Apple governs your document, pick one and apply it
consistently. See `tech-writing` → `references/style-guides.md`.

**Referring to a group of subsections:** use "the following sections", never
"this section" or "these sections".

**Anchors.** See [references/linking.md](references/linking.md) for adding a
custom `id` to a heading and for keeping links alive when a heading is renamed.

## Paragraphs

- One idea per paragraph, in the fewest sentences possible.
- Put the most important information first. Readers don't read every word.
- More than 5-6 sentences usually means the paragraph is carrying too much—but
  don't split a paragraph that holds one idea, and don't lengthen sentences to
  reduce the sentence count.
- A one-sentence paragraph is fine.
- Left-align. Never center, full-justify, or right-align.
- Never force a line break inside a sentence or paragraph.

## Lists

Four types. Pick by the shape of the data:

| Type | Use for | HTML |
| --- | --- | --- |
| Numbered | Items where sequence matters: steps, phases, priorities | `ol`, `li` |
| Bulleted | Items with no sequence: options, examples | `ul`, `li` |
| Description | Term/definition pairs you want to draw attention to, such as a glossary | `dl`, `dt`, `dd` |
| Description with bulleted run-in headings | Introductory term plus explanation, when you want to save space | `ul`, `li` |

Nested numbered lists use lowercase letters, then lowercase Roman numerals.

**Never use a list for a single item.** Use other formatting to set it off.

### Introducing a list

Introduce with a **complete sentence**, not a fragment the list items complete.
End with a colon if the list follows immediately, a period if other material
(such as a note) comes between. If the preceding heading is enough context, no
introduction is needed.

| Recommended | Not recommended |
| --- | --- |
| Use the **Submit** button for any of the following purposes: | Use the **Submit** button to: |
| To get the USB driver, follow these steps: | To get the USB driver: |
| If you need to add an instance manually, do the following: | If you need to add an instance manually: |

Under an "Objectives" heading, the heading itself is the introduction—don't add
"In the following tutorial, you will complete the following tasks:".

`the following` works as a noun phrase; you don't need a noun after it unless it
adds clarity.

### Capitalization and end punctuation

**Numbered, lettered, and bulleted lists.** Start each item with a capital
letter unless case carries meaning (glossary terms, for example). End each item
with a period, except when the item:

- is a single word,
- contains no verb,
- is entirely in code font, or
- is entirely link text or a document title.

If a list ends up inconsistently punctuated, either rewrite for parallel
construction or add end punctuation everywhere.

**Description lists.** Capitalize each `dt`; no period on the term; a period at
the end of each `dd`.

**Run-in headings.** Capitalize the heading. End it with a period or a
colon—consistently within the list. Then:

- Text after a period starts with a capital letter and ends with a period.
- Text after a colon starts lowercase. End with a period only if it contains a
  verb or expresses a standalone thought; a list of short phrases without verbs
  takes no period.

Never use a dash to separate an item from its description.

Recommended:

- Big: a short word
- Relevant: a fancy word
- Coffee: latte, mocha, cappuccino, espresso, macchiato

### Other list rules

- Parallel syntax across all items in a list.
- Any list item can hold multiple paragraphs—use `p` elements, not `br`.
- Reverse order: `<ol reversed>`. Manual numbering: the `value` attribute, but
  avoid it, since inserting items later breaks it.
- **Comma-separated lists in a paragraph** use serial commas. Never end with
  `etc.` or `and so on`; introduce the list so it's clear it isn't exhaustive:
  "The service processes data like event logs, clickstream data, and e-commerce
  transactions."
- Don't add an explanatory phrase to only one item in a list. Convert to a
  description list and explain them all.

## Procedures

The full ruleset is in [references/procedures.md](references/procedures.md). The
essentials:

- Introduce with a complete sentence: "To customize the buttons, follow these
  steps:" or "Customize the buttons:"—not "To customize the buttons:".
- One action per step. First word of each step is an imperative verb.
- **Location before action:** "In Google Docs, click **File > New >
  Document**."
- **Goal before action:** "To start a new document, click **File > New >
  Document**."
- `Optional:` as the first word of an optional step—not `(Optional)`.
- A single-step procedure is a bulleted item, not a numbered list of one.
- Sub-steps use lowercase letters, then Roman numerals. A step with sub-steps
  ends in a colon or period, like a list introduction.
- Include "and then press **Enter**" inside the step, not as a separate step.
- No keyboard shortcuts in procedures—"Copy the command, and then paste it".
- No `please`. No `simply`, `easily`, or `quickly`.
- Avoid "run the following command"—say what the command does: "In AWS
  CloudShell, deploy the load generator:".
- When there's more than one way, document the best one. Prefer the procedure
  that works with a keyboard alone, then the shortest.
- Don't repeat a procedure—reference and link to it.
- No directional language. If an element is hard to find, use its icon and label
  or add a screenshot.

### Prerequisites and verification

Google's procedures guidance covers the steps themselves but says little about
what surrounds them. Red Hat's modular pattern fills the gap, and it's worth
following regardless of which guide governs, because it's what readers actually
need:

| Section | Contents |
| --- | --- |
| Short description | One or two sentences on what the reader accomplishes. Required for every module under Red Hat; a good habit everywhere. |
| **Prerequisites** | Conditions that must be true before starting, written as checks rather than instructions: "JDK 11 or later is installed." "You are logged in to the Administration Portal." |
| **Procedure** | The numbered steps. |
| **Verification** | How the reader confirms it worked—the command to run, the output to expect, the state to observe. |
| **Troubleshooting** | What to do when it didn't work, where failure is likely. |
| **Next steps** | Where to go from here. |

Two details specific to prerequisites:

- **Passive voice is acceptable here**, and often correct—the actor may be
  unknown or may be someone other than the reader ("A configuration is enabled by
  your system administrator"). Avoid imperatives.
- **Keep the list parallel.** If one bullet is a complete sentence, make them all
  complete sentences. Mixing active and passive within the list is fine.

Don't add a lead-in sentence under a `Prerequisites` or `Procedure` heading unless
it aids navigation—a long prerequisite list you want to group, or a complex
procedure where you need to stress that every step is required. When you do add
one, make it a complete sentence.

Verification and troubleshooting are the two sections writers skip most often,
and the two readers need most when something fails. Include them.

## Tables

**List or table?**

| Item shape | Present as |
| --- | --- |
| Each item is one unit | Numbered, lettered, or bulleted list |
| Each item is a pair of related values | Description list, sometimes a table |
| Each item is three or more related values | Table |

Don't use tables for page layout, for code snippets, for a one-column list, or
to split a long one-dimensional list into columns. Tables are for
two-dimensional data. A single-row table is usually the wrong choice, though
reference docs sometimes want one for layout consistency. Avoid tables in the
middle of a numbered procedure.

**Rules:**

- Introduce every table with a complete sentence—not all screen readers
  pre-announce a table. Colon if the table follows immediately, period
  otherwise. Refer to position with "the following table" or "the preceding
  table".
- Never put a table in the middle of a sentence.
- Captions: optional for a single table; required when several appear close
  together. Use a `caption` element as the first child of `table`, in the form
  `<b>Table 1.</b> Prehistoric birds`, sentence case, no trailing period. Refer
  to it as "table 2"—lowercase unless it starts a sentence.
- Avoid linking to a table; refer to it by number.
- No styling on the `table` element. Never convey a header row through font or
  background color—use `th`.
- `th` for the first row and first column only, plus `scope` where both exist.
- Never merge cells (`colspan`, `rowspan`).
- Sort rows logically, or alphabetically when there's no logical order.
- Split long or complex tables—especially with multiple header rows—into
  several tables.
- Sentence case and concise wording in column heads, with no end punctuation.
- Cells can hold multiple paragraphs; use `p`, not `br`.
- Never present information through an image or symbol alone; add a descriptive
  `alt`.
- Prefer responsive table CSS.
- Avoid footnotes. If you must, place them immediately after the table.

## Notices

Notices offset information that isn't part of the flow. But readers skip
elements outside their focus of interest, so write the content as regular text
first and then decide whether it needs to be a notice.

Don't stack notices, and don't use many on a page—they lose their visual
distinctiveness.

| Type | Use for |
| --- | --- |
| **Note** | An aside or tip: useful, not critical. |
| **Caution** | Proceed carefully. "We don't recommend using a broad `0.0.0.0/0` range." |
| **Warning** | "Don't do this," or the step is irreversible—data loss, lost money, security breach. |
| **Success** | A successful action or error-free status. Interactive or dynamic content only. |

Use a note only when all three are true: the information is relevant but not
necessary right now; interrupting the reader here isn't an obstacle; and the
information isn't a continuation, a result, or a pointer to more information.

**Never** use a note for a cross-reference, for prerequisites or earlier steps
(that information belongs before the step), for a full procedural step, for
anything the reader needs in order to succeed, or for information that merely
restates what precedes it.

HTML, when the site doesn't specify: `<aside class="note"><b>Note:</b> All VPC
networks include firewall rules.</aside>`

**The taxonomy differs by guide.** Under Red Hat the types are NOTE, IMPORTANT,
WARNING, and TIP—and CAUTION is not permitted, because their publishing
platform doesn't fully support it. Under Google they're Note, Caution, Warning,
and Success. The judgment about *whether* something should be a notice is the
same either way; only the labels change. Never put a procedure inside a notice,
and never use a plural heading such as "Notes".

## Links

Full detail in [references/linking.md](references/linking.md). The essentials:

- Be selective. Each link is a decision for the reader and a chance to lose
  their place. Prefer giving brief context on the page over linking away.
- Link text is either the exact page title or a descriptive phrase capitalized
  as part of the sentence. Important words first, short, unique within the page.
- Never `click here`, `this document`, `read this`, or a bare URL as link text.
- Introduce a standalone cross-reference with "For more information, see..." or
  "For more information about..., see...". Use `about`, never `on`. Use `see`,
  not `refer to`.
- Include both the long form and the abbreviation in link text: `Amazon
  Elastic Kubernetes Service (Amazon EKS)`.
- Punctuation, quotation marks, and italics go outside the link.
- Explain unexpected behavior: downloads (name the file type), mailto links,
  same-page jumps, links to another page's section.
- Never force `target="_blank"`. If a link must open a new tab, say so in the
  link text.
- No external-link icons. If it matters that the reader is leaving the site, say
  so in the text.
- No duplicate links to the same destination on a page, unless the page is long,
  has multiple entry points, or the second link targets a specific section.

## Numbers, dates, times, and units

Full detail in [references/numbers-dates-units.md](references/numbers-dates-units.md).
The essentials:

- Spell out zero through nine, any number that starts a sentence, a number
  immediately followed by a numeral ("fifteen 100,000-byte files"), and casual
  quantities ("thousands of combinations").
- Use numerals for 10 and up, and always for versions, technical quantities,
  page and chapter numbers, prices, percentages, dimensions, measurements,
  decimals, negatives, fractions, ranges, and numbers in a mathematical
  expression. Also for a number under 10 that appears alongside one over 9.
- Spell out ordinals: `first`, `twelfth`, `forty-third`—never `1st`.
- Avoid Roman numerals except for sub-steps.
- Percentages: `40%`, no space. `Forty percent` when it starts a sentence.
- Commas in numbers of four digits or more: `1,532,784` and `2,000`. Period for
  the decimal point. No separators to the right of the decimal.
- A leading zero on decimals below one: `0.3 inches`. Decimals are plural even
  at 1.0: `1.0 inches`.
- Dimensions use a lowercase `x` with no spaces: `192x192`.
- Non-breaking space between a number and its unit: `64&nbsp;GB`, `25&nbsp;mm`.
  No space for currency, percent, or degrees of an angle: `$10`, `65%`, `180°`.
  Temperature: `50&nbsp;&deg;C`, `300&nbsp;K`.
- Repeat the unit in a range and use `to`, not a hyphen: `-40 °C to 85 °C`.
- Prefer `per` to a slash: `requests per day`. `Gbps`, not `Gb/s`.
- Match the byte system to the technology: don't write `MB` when you mean `MiB`.
- Dates: `January 19, 2017`; `Tuesday, April 27, 2021`; `January 2017` with no
  comma. Numeric only when forced, and then `YYYY-MM-DD`. Never `04/05/09`.
  A date mid-sentence takes a comma after the year.
- Times: 12-hour clock, `3:45 PM`, `3 PM`, ranges with a hyphen. Avoid time
  zones; when needed, spell out the region and add `(UTC-8)`.
- Never refer to seasons—use the month, quarter, or temperature.

## Images

Full detail in [references/images.md](references/images.md). The essentials:

- Use an image only when it explains something words can't. Never an image of
  text, code, or terminal output.
- SVG when possible, PNG otherwise; no transparent backgrounds; MP4 rather than
  animated GIF.
- Crop screenshots to the relevant area. Be consistent about OS and appearance
  across a doc set. Never include PII—cover it with a 100%-opacity solid
  overlay, never a blur.
- Introduce every image with a complete sentence. Screenshots immediately
  following the procedural text that describes them don't need one.
- Every `img` needs an `alt` attribute, even if empty. Decorative and
  redundant-with-text images take `alt=""`. Alt text: 155 characters or fewer, a
  full sentence or noun phrase, punctuated, no "Image of", no all-caps.
- Any new information in a figure must also appear in the text—as a figure
  description if the caption can't carry it.
- Captions are optional; when numbered, use `<b>Figure 1.</b> Description`, a
  complete sentence, with end punctuation. Refer to "figure 1", never "the image
  above".
- Never use image maps. Don't center images or put an `img` inside a `p`. Use
  the site's CSS for placement, and `srcset` for high-resolution variants.

## Footnotes

Avoid them—they aren't accessible and complicate localization. Use a
cross-reference, a note, or a parenthetical instead. If a footnote is
unavoidable, use a superscript number (`<sup>1</sup>`).

## References

- [references/procedures.md](references/procedures.md)—full procedure ruleset
  with the summary table
- [references/linking.md](references/linking.md)—cross-references, link text,
  link styling, heading anchors
-
  [references/numbers-dates-units.md](references/numbers-dates-units.md)—numbers,
  dates, times, currency, units, mathematical notation, phone numbers
- [references/images.md](references/images.md)—figures, alt text, captions,
  descriptions, high-resolution images
