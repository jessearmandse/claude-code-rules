---
name: tech-writing
description: Write and edit clear technical documentation: READMEs, guides, release notes, runbooks, design docs, API guides, changelogs. Use when drafting or reviewing any prose deliverable, or for a style question mid-draft. Covers voice, tone, audience, accessibility, inclusive language, must/can/might wording, and text formatting. Google developer documentation style by default. Entry point for tech-writing-grammar, tech-writing-structure, and tech-writing-code-ui.
license: MIT
metadata:
  default_guide: Google developer documentation style guide (https://developers.google.com/style)
  also_covers: Apple Style Guide; Red Hat supplementary style guide
  retrieved: 2026-08-19
---

# Technical Writing

The job is to prevent bad writing and make technical documentation clear. The
reader is busy, scanning for one specific answer, and may not be a native English
speaker. Everything below serves that reader; where a rule stops serving them,
the rule loses.

These skills encode **Google's developer documentation style as the default**,
because it's the closest fit for developer and research prose. Two other guides
govern in their own territory—Apple for Apple-platform and in-app text, Red Hat
for Linux, container, and modular documentation. See
[references/style-guides.md](references/style-guides.md) for which guide governs
what, the dozen rules all three agree on, and the handful where they genuinely
conflict.

**These files are not exhaustive and don't try to be.** They carry the guidance
that changes what you write. For an edge case they don't cover, follow the
resolution order in `references/style-guides.md` rather than guessing or
stalling.

This is the entry point. Three companion skills hold the mechanics:

| Skill | Covers |
| --- | --- |
| `tech-writing-grammar` | Voice, person, tense, pronouns, plurals, capitalization, abbreviations, all punctuation, word list |
| `tech-writing-structure` | Headings, paragraphs, lists, tables, procedures, notices, links, numbers, dates, images |
| `tech-writing-code-ui` | Code font, UI elements, commands, placeholders, code samples, API reference, HTML/Markdown, names and example data |

Load a companion skill when you reach its subject matter. Don't load all four
to fix one sentence.

## Workflow

1. **Name the document type.** Task-based (quickstart, how-to, tutorial),
   conceptual (overview, architecture), reference (API, CLI), or time-stamped
   (release notes, blog post, incident report). The type decides heading
   phrasing, tense, and whether time-based words are allowed.
2. **Name the governing guide.** Google by default; Apple for Apple-platform or
   in-app text; Red Hat for Linux, container, and modular docs. This decides
   contractions, tone, placeholder format, and heading capitalization, which the
   guides disagree about. See
   [references/style-guides.md](references/style-guides.md).
3. **Name the reader.** Who is "you" in this document—a developer, an
   operator, a researcher? Say it explicitly near the top when it isn't obvious.
   Then stay consistent: `you` is always that person.
4. **Draft against the ten core rules** below.
5. **Apply mechanics** with the companion skills.
6. **Run the review pass** in [references/review-checklist.md](references/review-checklist.md).

When asked to *review* rather than write, report each issue as: location, the
offending text, the rule, and a compliant rewrite. Don't invent rules—if it
isn't in these files or the governing guide, say so. A rule from a guide that
doesn't govern this document is not a finding.

## The ten core rules

1. **Second person.** `you`, not `we` or `the user`. The imperative implies
   `you`: "Click **Submit**."
2. **Active voice.** Make clear who performs the action.
3. **Present tense.** "The server sends an acknowledgment," not "will send."
4. **Condition before instruction.** "To delete the document, click **Delete**,"
   not "Click Delete if you want to delete the document."
5. **Sentence case** for every title, heading, caption, label, and table
   header. No period at the end of a heading.
6. **Serial commas.** "zones, regions, and multi-regions."
7. **Code font for code-related text; bold for UI elements.** See the
   text-formatting summary below.
8. **Numbered lists for sequences, bulleted lists for everything else,
   description lists for term/definition pairs.**
9. **Descriptive link text.** Never "click here" or a bare URL.
10. **Unambiguous dates.** "January 19, 2017" or `2026-08-19`, never
    `04/05/09`.

## Voice and tone

Aim for a knowledgeable friend who understands what the developer is trying to
do. Casual, natural, approachable—not pedantic, not pushy, not dry. Don't
write the way you speak; speech is more verbose than documentation should be.

| Too informal | Just about right | Too formal |
| --- | --- | --- |
| Dude! This API is totally awesome! | This API lets you collect data about what your users like. | The API documented by this page may enable the acquisition of information pertaining to user preferences. |
| Then—BOOM—just garbage-collect, and you're golden. | To clean up, call the `collectGarbage` method. | Please note that completion of the task requires the following prerequisite: executing an automated memory management function. |

Avoid: buzzwords and jargon; cuteness; figurative language and metaphor;
placeholder phrases (`please note`, `at this time`); choppy or long-winded
sentences; starting every sentence with the same phrase (`You can`, `To do`);
pop-culture references; exclamation marks; phrasing that denigrates any group;
`let's do something`; `simply`, `it's easy`, `quickly` in a procedure; internet
slang (`tl;dr`, `ymmv`).

Don't use `please` in instructions. "To view the document, click **View**"—not
"please click."

Techniques that work: ask yourself "what am I actually trying to say?" and write
that answer down; read the sentence out loud; use transitions (`Though`,
`This way`) to keep paragraphs from feeling stilted.

## Prescriptive documentation

Recommend a path. Don't hand the reader a menu of options and leave them to
choose. Prescriptive writing shapes the document's purpose, its example
scenarios, and which command flags you show.

The ambiguity to avoid is `should` standing in for a **requirement or a
recommendation**, where it leaves the reader unsure whether they have to act.
Decide what you actually mean:

| You mean | Write |
| --- | --- |
| Action is required | `must`, or a plain imperative: "Do the following before you continue." |
| Action is recommended | "We recommend ..." / "Google recommends ...". `should` is OK for a generally recognized practice ("You should use a strong password"). |
| Action is optional | `can`: "You can also use approach B." |
| Outcome is expected | State it: "The process returns 10 items." |
| Outcome is possible | `might` or `can`: "The process can take about 30 minutes." |
| State is actual | Be specific: "You must set the value to `true`" / "The server sets the value to `true`" / "If the value is `false`, follow these steps." |

**House override:** `should` is fine for stating the *expected behavior* of a
system—that's a different use from a requirement or a recommendation, and it
isn't ambiguous. "The job should finish within five minutes" describes what you
expect to observe. What to avoid is `should` where an obligation is meant.

A requirement usually reads better stated directly than with `must` bolted on:
"Don't track API keys in a git repository. Store them in the OS keychain or a
password manager rather than in plain text."

Also avoid `could` and `would`—use `can`. Reserve `may` for policy and legal
text.

## Timeless documentation

Document how the product works now. Don't anchor prose to a point in time or
assume the reader knows earlier versions.

Avoid these words when describing capabilities: `as of this writing`,
`currently`, `does not yet`, `eventually`, `existing`, `future`, `in the
future`, `latest`, `new`, `newer`, `now`, `old`, `older`, `presently`,
`at present`, `soon`.

| Recommended | Not recommended |
| --- | --- |
| These subcommands let you interact with HTTP load balancing. | These **new** subcommands let you interact with HTTP load balancing. |
| The following command-line options aren't supported: | The following options aren't **currently** supported: |

Time-based words are fine in release notes, blog posts, and other time-stamped
content, and `soon` is fine for a state change ("The VM goes offline soon after
you send the shutdown command"). If you must use `new`, give a reference point:
"The January 14, 2021 release of Amazon Athena includes a new resource panel."

**Never pre-announce.** Don't document future features or products, even
innocuously, without legal approval.

## Don't make excessive claims

An excessive claim asserts performance or cost that the reader can't verify,
asserts security that a single incident would invalidate, or disparages a
third-party product. Judge against what might be true later, not only today.

- Avoid superlatives: `best`, `simplest`, `fastest`, `never`, `always`. Be
  careful with `ensure` and `guarantee`.
- Cite the source for any specific performance number.
- Say a feature "helps with security" or "is designed for security," not that
  it *prevents* attacks.

| Recommended | Not recommended |
| --- | --- |
| Our product distributes datasets in memory across a cluster, so it can be faster for this scenario than ExampleCorp's product. For more information, see [Performance comparison]. | Our product is faster than ExampleCorp's product. |
| Using our security product is part of a strategy that helps prevent account takeovers from phishing attacks. | Our security product prevents account takeovers from phishing attacks. |

## Accessibility, global audience, inclusive language

These three drive most of the guide's other decisions. The essentials:

- **No directional language.** Not `above`, `below`, `left-hand side`. Use
  `preceding`, `earlier`, `following`. What's on the right in a left-to-right
  language is on the left in a right-to-left one, and nothing is "below" for a
  screen reader.
- **Refer to controls by label, never by appearance.** "Click **Save**", not
  "click the bell icon."
- **Fewer than 26 words per sentence.** Break up walls of text; put the
  distinguishing information in the first sentence.
- **Clear and direct, no double negatives.** "You can continue without a path,"
  not "A missing path won't prevent you from continuing."
- **Every image gets an `alt` attribute**, empty (`alt=""`) if decorative. Never
  put new information only in an image.
- **Simple words, short sentences, consistent terminology.** Use `use`, not
  `utilize` or `leverage`. One term per concept, capitalized the same way every
  time.
- **Keep helper words** that conversational English drops: `then`, `that`,
  `of`, `that`/`which`. "If the key is not found, **then** the default value is
  returned."
- **Avoid phrasal verbs**, idioms, humor, seasons, holidays, and
  culturally-specific references. `set up`, `log in`, and `sign in` are fine.
- **Singular `they`.** Never `he/she`, `(s)he`, or a gendered pronoun for an
  unspecified person.
- **No ableist or graphic language.** Not `sanity check`, `crazy`, `cripples`,
  `dummy value`, `hangs`, `hit`. Use `final check`, `baffling`, `slows down`,
  `placeholder`, `doesn't respond`, `click`.
- **Non-inclusive established terms**: name the term once in parentheses, then
  use the replacement. "add them to an allowlist (sometimes called a
  whitelist)." If the term is a code keyword, keep it in code font only:
  "Start the replica by using the `START SLAVE` statement."

Full detail, including disability language and the jargon decision tree, is in
[references/principles.md](references/principles.md).

## Don't copy third-party content

Paraphrase and link instead—text, images, code, logos, and speech alike.
Licenses vary and you can't assume reuse is permitted. Details, including the
attribution cases, are in
[references/principles.md](references/principles.md).

## Text-formatting summary

| Formatting | Use it for |
| --- | --- |
| **Bold** (`<b>`, `**`) | UI element names; run-in headings, including the label of a notice. Nothing else. Prefer `**` over `__` in Markdown. |
| *Italic* (`<i>`, `_`) | A term you are defining on first mention; words as words; mathematical and version variables; titles of full-length works (unless linked); emphasis, sparingly. Prefer `_` over `*` in Markdown. |
| Underline | Link text only. |
| `Code font` (`<code>`, backticks) | Code in text, inline code, user input. Use `<pre>` or a code fence for blocks. |
| Capitalization | American English rules; sentence case in all headings, titles, captions, and navigation; all-caps for placeholders. |
| "Quotation marks" | Titles of short works (unless linked); direct quotes; a metaphorical term that isn't established in the domain. Straight marks only. |
| Font, size, color | Never override the site's global styles. Use semantic markup instead of manual styling. |

Full detail: [references/text-formatting.md](references/text-formatting.md).

## Break the rules when it serves the reader

The source guide is a house style, not an objective standard. Follow an
established convention in the documentation set you're editing over a rule
here, and say so when you deviate deliberately.

## References

- [references/style-guides.md](references/style-guides.md)—which guide governs
  which document, the rules all three agree on, where they conflict, and how to
  resolve an edge case these files don't cover
- [references/principles.md](references/principles.md)—accessibility, global
  audience, inclusive language, jargon, disability language, third-party content
- [references/text-formatting.md](references/text-formatting.md)—full
  formatting rules, HTML and Markdown equivalents
- [references/review-checklist.md](references/review-checklist.md)—the review
  pass, banded by severity and gated by what the document contains
