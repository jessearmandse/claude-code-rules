---
name: tech-writing-grammar
description: Language, grammar, and punctuation for technical documentation: active voice, second person, tense, pronouns, that vs which, singular they, plurals, possessives, capitalization and sentence case, abbreviations, contractions, anthropomorphism, and every punctuation mark. Includes a curated word list of terms to avoid. Companion to the tech-writing skill.
license: MIT
metadata:
  source: Google developer documentation style guide (https://developers.google.com/style)
  retrieved: 2026-08-19
---

# Language, Grammar, and Punctuation

Sentence-level mechanics for developer documentation. For voice, tone,
audience, and the review workflow, see `tech-writing`.

## Grammar decisions, in order of frequency

### Active voice

Make the doer the grammatical subject. In passive voice it's easy to leave out
who acts, and the reader can't tell whether it's them, the server, or an end
user.

- Recommended: Send a query to the service. The server sends an
  acknowledgment.
- Not recommended: The service is queried, and an acknowledgment is sent.

Naming the actor with `by` is still worse than recasting the sentence.

Passive is acceptable to emphasize the object ("The file is saved"), to
de-emphasize the actor ("Over 50 conflicts were found in the file" rather than
"You created over 50 conflicts"), or when the actor doesn't matter ("The
database was purged in January").

### Second person

Use `you` and `your`, not `we`, `our`, or `us`. Assume the reader is the person
doing the task. Reserve the word `user` for the user of the software your reader
is building.

| Recommended | Not recommended |
| --- | --- |
| The following sections describe how you can create a website. | ...how we can create a website. |
| Consider adding a description to your table. | Let's add a description to our table. |
| This document shows you how to develop an app for your organization. | This document shows the user how to develop an app for their organization. |

Use the imperative for instructions—`you` is implied: "Click **Submit**."
Imperative in running text is fine once the addressee is established, but
consider whether it should be a real procedure instead.

Use second person for what the reader does and third person for what the
software or an end user does. In API docs, state facts about programming
elements in the third person and address the reader as `you` when telling them
what to do.

First-person plural is acceptable for the authoring organization when the
antecedent is clear: "Example Organization provides A and B, but we don't provide
C and D." Also acceptable in FAQ questions and in signed commentary.

### Present tense

- Recommended: Send a query to the service. The server sends an acknowledgment.
- Not recommended: ...The server will send an acknowledgment.

Future tense is fine for something genuinely later: "The file will be archived
the next time the backup process runs." It's also right for asynchronous
behavior: "A message is sent that will notify any Pub/Sub subscribers."

Never use future tense for what a product will do after the next release. Avoid
the hypothetical `would`.

### Sentence structure: condition first

Mention the circumstance, condition, or goal before the instruction, so the
reader can skip an instruction that doesn't apply.

| Recommended | Not recommended |
| --- | --- |
| For more information, see [link]. | See [link] for more information. |
| To delete the entire document, click **Delete**. | Click **Delete** if you want to delete the entire document. |
| If your app is located in one of the following regions, using custom domains might add latency: | Using custom domains might add latency if your app is located in one of the following regions: |

### Anthropomorphism

Don't give software or hardware human qualities.

- Recommended: A `Delimiter` object specifies where to split a string. / The PC
  detects a new device.
- Not recommended: A `Delimiter` object tells the splitter where a string should
  be broken. / The PC sees a new device.

### Pronouns

**Ambiguous references.** Repeat the noun when the pronoun could point to more
than one thing.

- Recommended: If you type text in the field, the text doesn't change.
- Not recommended: If you type text in the field, it doesn't change.

Follow a demonstrative pronoun with a noun: "Set this **value** to `true`," not
"Set this to `true`." "These **approaches** are your best options," not "These
are your best options."

**Singular they.** Never `he`, `him`, `his`, `she`, `her` as gender-neutral,
and never `he/she` or `(s)he`.

**that versus which.** `that` introduces a restrictive clause and takes no
comma—"The echidna that has a long snout is furry" describes one particular
echidna. `which` introduces a nonrestrictive clause and takes a comma—"The
echidna, which has a long snout, is furry" describes all echidnas.

Don't drop these pronouns—they prevent ambiguity and translate better:

| Recommended | Not recommended |
| --- | --- |
| Right-click the link that you want to open. | Right-click the link you want to open. |
| You can use other option parameters, which are described in the following section. | ...other option parameters, described in the following section. |

Use `who` for people (`that` is also acceptable). `whose` works for people,
animals, and things: "Examine the variables whose values are set at compile
time."

### Articles

Include `a`, `an`, and `the`. Don't drop them for brevity, including in headings.

- Recommended: Create a VM instance
- Not recommended: Create VM instance

Choose `a` or `an` by the sound of the next word, not its letter. The guide's
word list settles the contested cases: "a SQL", "a FHIR", "an SAP".

Don't put `the` before a product name unless the name modifies something else.
Do use `the` before tool and API names: "The Transcoder API", "The `gcloud`
CLI". See `tech-writing-code-ui` for product names.

### Prepositions

Ending a sentence with a preposition is fine. Put it where the sentence reads
most easily.

- Recommended: ...see the client library documentation for the language you're
  interacting with.
- Not recommended: ...for the language with which you're interacting.

Include prepositions that add clarity, drop the rest, and don't stack them. For
which preposition goes with which UI element, see `tech-writing-code-ui`.

### Contractions

Use common two-word contractions—`you're`, `don't`, `there's`. Negation
contractions are especially recommended: a scanning reader can miss the word
`not`, but nobody misreads `don't` as `do`. If you need the negative emphasized,
use `is <em>not</em>`.

**This one flips by guide.** Google and Apple both recommend contractions. Red
Hat **avoids** them in product documentation, because the expanded form is
unambiguous for translation and for readers whose first language isn't English —
though they allow them in quick starts and other conversational content. If your
document is heading for translation or a largely non-native audience, expand
them; the reasoning behind Google's rule (a scanning native reader) doesn't apply
there. See `tech-writing` → `references/style-guides.md`.

Never invent contractions (`guides're`, `browser's` for "browser is") and never
use three-word contractions (`mightn't've`).

### Possessives

- Singular nouns, including those ending in `s`: add `'s`. "Modify each vector's
  record." "Raise the storage class's quota."
- Plural nouns ending in `s`: add an apostrophe only. "Extend the models'
  capabilities."
- Plural nouns not ending in `s`: add `'s`.
- If a possessive reads awkwardly, rewrite. "Analyze the business data," not
  "Analyze the businesses' data." "The rule that the Federal Trade Commission
  (FTC) issued," not "The Federal Trade Commission's (FTC's) rule."
- Never use `'s` to form a plural.

**Product, feature, and company names.** Don't form a possessive from a feature
name, product name, or trademark when describing function or
performance—regardless of who owns it. Use the name as a modifier or rephrase
with `of`.

- Recommended: monitor Google Search performance / monitor the performance of
  Google Search
- Not recommended: monitor Google Search's performance

A company name takes `'s` ("Google's new office is nearby") but not when used as
a trademark ("The capabilities of Google's Search" is wrong).

**Code items.** Never form a possessive from a code item. "Compare the number to
the `wordCount` method's return value" or "to the value returned by the
`wordCount` method"—never "`wordCount`'s return value."

### Pluralization

Standard US English plurals. Never `'s`.

- Long or complex subjects: check agreement. "Confirm that the number of entries
  listed in the directory **is** accurate."
- Subjects joined by `and` or `or`: "The request payload and header information
  **are** logged." "Either the API keys or service account **wasn't**
  authenticated."
- `one or more` takes a plural; `more than one` takes a singular. "If one or
  more tests fail..." "You can create more than one instance at a time."
- Abbreviations pluralize like words: `APIs`, `IDEs`. Add `es` after `s`, `sh`,
  `ch`, `x`: `OSes`, `BMXes`. Never `API's`.
- Spelled-out term and abbreviation must match in number: `virtual machines
  (VMs)`, not `virtual machines (VM)`.
- Units: singular only for exactly one. `0 degrees`, `0.5 degrees`, `1 degree`,
  `15 degrees`. Don't pluralize an abbreviated unit: `64 GB`, never `64 GBs`.
- Never put optional plurals in parentheses. Not `API key(s)`, not
  `value(s)`/`child(ren)`. Pick one form, or use `one or more`.
- Class names stay singular; add a plural noun instead: `Intent` objects,
  `Activity` instances—never `Intent`s or `Intents`.

### Capitalization

Standard American English rules, plus:

- No unnecessary capitalization. Before capitalizing, ask why.
- Never rely on capitalization to convey meaning. A casual reader won't catch
  `Pod` versus `pod`.
- No all-caps except official names, always-capitalized abbreviations, and code
  that uses all-caps.
- No camel case except official names and code.

**Titles and headings.** Sentence case: capitalize the first word, the first
word after a colon, and proper nouns. No trailing period. When referencing a
title from a document that follows this guide, use sentence case even if the
original used title case; when referencing an outside work, keep its original
capitalization.

**After a colon.** Lowercase, unless what follows is a proper noun, a heading, a
quotation, or text after a label such as `Note` or `Caution`.

**Elsewhere.** Sentence case for captions, image labels and callouts, list
items, and every element of a table—contents, headings, labels, captions.
Lowercase glossary and index terms unless they're proper nouns; sentence case
for glossary definitions.

**Hyphenated words at the start of a sentence or heading:** capitalize only the
first element, unless a later element is a proper noun.

**Don't name a casing style.** `camel case` and `snake case` don't localize and
aren't standardized. State the requirement and give an example: "Enter the value
with no spaces between words and the first letter of each word capitalized—for
example, `AssertionAccount`."

### Abbreviations

Acronyms are pronounced as words (`NATO`, `scuba`); initialisms are spelled out
letter by letter (`CIA`, `FYI`). The distinction rarely matters—`acronym` is
fine for both. Shortened words are partial words, sometimes with a period
(`Dr.`, `etc.`, `min`, `CA`).

Short forms of words—`app`, `demo`, `sync`—are not abbreviations and take no
period. The test: if you say it as a word, treat it as a word.

**When to spell out.** Spell out on first mention with the abbreviation in
parentheses, then use the abbreviation alone. Italicize both forms:
"*Border Gateway Protocol* (*BGP*)". Capitalize the spelled-out form only if it
is a proper noun—`data manipulation language (DML)`, not `Data Manipulation
Language (DML)`. Include the abbreviation in link text.

Consider the audience. Don't spell out `application programming interface` for
developers who already know `API`, and don't spell out `portable document
format`—it doesn't help anyone understand what a PDF is. These rarely need
spelling out: `AI`, `API`, `DVD`, file formats such as `PDF` and `XML`, `HTML`,
`PC`, `RAM`, `REST`, units such as `MB` and `GiB`, `URL`, `USB`.

Don't abbreviate terms unrelated to the document's topic:

- Recommended: The internet of things (IoT) service can connect to sensors in
  low Earth orbit.
- Not recommended: The IoT (internet of things) service can connect to sensors
  in LEO (low Earth orbit).

If the first mention is in a heading, use the abbreviation there and spell it
out in the first paragraph that follows.

**Never use:** `i.e.` (use `that is`), `e.g.` (use `for example`), internet
slang (`tl;dr`, `ymmv`, `RTFM`), abbreviations that need slashes (`c/o`, `w/`),
symbol substitutions (`10x`—write `10 times`), and `approx.` where
`approximately` fits.

**Periods.** None after acronyms or initialisms. A period after a shortened
word, except date and time abbreviations. None after a short form spoken as a
word. None in country, US state, or DC abbreviations.

**Never use an abbreviation as a verb.** "Use SSH to log in to your remote
shell," not "Then ssh into your remote shell."

### Verbs in reference documents

Describe what a method does, not what the developer does with it—so the verb
takes an `-s`.

- Recommended: `tasks.insert`: Creates a new task on the specified task list.
- Not recommended: `tasks.insert`: Create a new task on the specified task list.

## Punctuation

The full ruleset — serial and other commas, colons, semicolons, dashes,
hyphens, parentheses, periods, quotation marks, ellipses, slashes, exclamation
points — is in [references/punctuation.md](references/punctuation.md).

The three that come up most often:

- **Serial comma**, always, before the final `and` or `or`.
- **Em dash**, no spaces around it. Never an en dash or a double hyphen
  standing in for one.
- **Straight quotation marks only**, never curly, with commas and periods
  inside them.

## References

- [references/word-list.md](references/word-list.md)—curated A-Z usage
  guidance: terms to avoid, replacements, and full entries for the auxiliary
  verbs and UI verbs. It is ~44 KB and every flagged term is one table row, so
  look a term up with `rg -i '^\| term' references/word-list.md` instead of
  reading the file
- [references/hyphens-and-compounds.md](references/hyphens-and-compounds.md)—the
  full hyphenation ruleset with exceptions
- [references/punctuation.md](references/punctuation.md)—every punctuation mark,
  with the Google/Apple/Red Hat differences noted
