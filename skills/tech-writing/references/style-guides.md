# Style guides: which one governs, and what to do when none of them do

These skills exist to **prevent bad writing and make technical documentation
clear**. They are not a transcription of any one style guide, and they don't
cover every edge case—no set of files could. What they do cover is the
guidance that changes what you write. For everything else, this page tells you
where to look and how to decide.

## Which guide governs

| You're writing... | Governing guide |
| --- | --- |
| Developer docs, READMEs, API guides, research write-ups, general technical prose | **Google** developer documentation style guide (the default these skills encode) |
| Docs for Apple platforms—macOS, iOS, iPadOS, visionOS—or any user-facing text in an Apple app | **Apple Style Guide**, for terminology and UI language especially |
| Linux, container, or enterprise-platform docs; anything using modular documentation or AsciiDoc | **Red Hat supplementary style guide**, which itself sits on top of IBM Style |
| Something else | Google, and note the gap in the house overrides |

Two documents in one repository can have different governing guides. A Swift
package's README follows Google; the in-app help text it ships follows Apple.

**Underneath all three:** *The Chicago Manual of Style* for style and usage,
*Merriam-Webster* for spelling—that's Apple's stated base and Google's fallback
for hyphenation. When Merriam-Webster lists several spellings, use the first.

## Resolution order

Work down this list and stop at the first answer:

1. **The convention already used in the document set you're editing.** An
   established convention beats an external rule. All three guides say this.
2. **The house overrides** in `references/review-checklist.md`.
3. **The governing guide** for this document, from the table above.
4. **These skill files.**
5. **Chicago / Merriam-Webster.**
6. **Decide, apply it consistently, and record it** in the house overrides so the
   next review doesn't re-litigate it.

Step 6 is the important one. An undocumented decision gets re-argued every time.

## Rules all three guides agree on

Convergence across three independently maintained guides means the rule isn't
house style—it's a real constraint on clear technical writing. Treat these as
settled and apply them everywhere:

- **Bold for UI element names.** All three.
- **`enter`, not `type` or `input`,** for putting information into a field. Apple
  and Red Hat state it explicitly; Google's verb list agrees.
- **Never use a code element, function, or method name as a verb.** Google:
  "`POST` the data" is wrong. Apple: "`ls` both directories" is wrong.
- **Never inflect a code element** to make it plural or possessive. Add a noun
  instead. Apple frames it as never mixing fonts within a word.
- **No `e.g.` or `i.e.`** Use `for example`, `such as`, `that is`.
- **No `please`** in instructions or cross-references.
- **No `and/or`.** Rewrite.
- **Spell out numbers zero through nine**, including ordinals; numerals for units
  and technical quantities regardless of size.
- **No `foo`, `bar`, `baz`** in examples. Use names that suggest the item.
- **Replace non-inclusive terms**, and when the term is a code keyword you can't
  change, name it once in code font and use the replacement afterward.
- **Descriptive link text** that tells the reader what they'll find.
- **Define abbreviations on first use**, spelled-out form first with the
  abbreviation in parentheses.
- **Avoid screenshots** where text will do, for accessibility and localization.

## Where they genuinely conflict

Pick by governing guide. Don't average them, and don't flag one guide's rule as a
violation in a document governed by another.

| Question | Google | Apple | Red Hat |
| --- | --- | --- | --- |
| **Contractions** | Recommended, especially negations (`don't` is harder to misread than `do not`) | Recommended—part of Apple's informal voice | **Avoid** in product docs, for translation and international audiences. OK in quick starts and conversational content |
| **Tone** | Conversational and friendly, "a knowledgeable friend" | Informal | **Less conversational** by default; adjust up for new users, down for API docs |
| **Heading capitalization** | Sentence case, always | **Department's choice** between sentence-style and title-style, except UI text | Sentence case, never headline-style |
| **Heading length** | Not specified | Not specified | **3-11 words, ~60-75 characters**—longer gets truncated in search results |
| **Placeholders** | `UPPER_SNAKE_CASE`, wrapped in `<var>` | *camelCase in italics*—`volumeName` | `<value_name>`—angle brackets, lowercase, underscores |
| **`above` / `below`** | **Never**—use `preceding`, `earlier`, `following` | **Allowed** for text or an object that closely precedes or follows | Not addressed |
| **Admonition types** | Note, Caution, Warning, Success | Not addressed | NOTE, IMPORTANT, WARNING, TIP. **Never CAUTION** (unsupported on their portal) |
| **Date format** | `January 19, 2017` | Not addressed | `3 October 2019` (day Month year), falling back to `October 3, 2019` when that's unclear |
| **Passive voice** | Avoid, with narrow exceptions | Not addressed | Avoid, **but acceptable in prerequisites** where the actor is unknown or is someone other than the reader |
| **Screenshot for a hard-to-find UI element** | Acceptable, and recommended over directional language | Not addressed | **Avoid**; if unavoidable, unique descriptive alt text |
| **Future releases** | **Never** pre-announce | Not addressed | Avoid, but permitted in release notes and deprecation notices using `anticipate`, `expect`, `plan`—never a specific release number or date, never a promise |

"Not addressed" means exactly that—the guide is silent, not that it disagrees.
Don't assert a position for a guide you haven't checked.

### Two conflicts worth knowing the reasoning for

**Contractions.** Google and Apple optimize for a native-English reader scanning
quickly; a scanning reader can miss the word `not`, and `don't` is
harder to misread than `do not`. Red Hat optimizes for translation and non-native
readers, where the expanded form is unambiguous. Both are correct for their
audience. Pick based on who reads your document, not which guide you like.

**`above` and `below`.** Google's ban is an accessibility and localization rule:
nothing is "below" for a screen reader, and left-to-right layout flips in
right-to-left languages. Apple permits them for something immediately adjacent,
where the spatial claim is actually true and the reference is unambiguous. The
house override in `review-checklist.md` follows Apple here: use directional
language when it describes a genuine spatial relationship, and drop it when the
meaning survives without it.

## Handling an edge case these files don't cover

1. **State the question as a rule**, not as a sentence you're stuck on. "Do I
   hyphenate a three-word modifier before a noun?" not "is this sentence OK?"
2. **Check the governing guide's word list or index first.** That's where most
   edge cases actually live:
   - Google word list: https://developers.google.com/style/word-list
     (a curated subset ships in `tech-writing-grammar/references/word-list.md`)
   - Apple Style Guide A-Z: https://support.apple.com/guide/applestyleguide/
     (PDF: https://help.apple.com/pdf/applestyleguide/en_US/apple-style-guide.pdf)
   - Red Hat word usage: https://redhat-documentation.github.io/supplementary-style-guide/#_word_usage
3. **Fall back to Chicago and Merriam-Webster.**
4. **If still unresolved, ask which reading serves the reader** and pick that one.
   Both guides that state a philosophy say the same thing: deviate from the
   guidance when it serves the reader.
5. **Record the decision** in the house overrides.

Don't stall a document on an unresolved style question. Make the call, note it,
keep writing.

## Guides

- Google developer documentation style guide —
  https://developers.google.com/style
- Apple Style Guide—https://support.apple.com/guide/applestyleguide/
  (Apple's own base: Chicago and Merriam-Webster; for interface *design*
  questions, Apple's Human Interface Guidelines, not the style guide)
- Red Hat supplementary style guide for product documentation —
  https://redhat-documentation.github.io/supplementary-style-guide/
  (sits on top of IBM Style; also see their Modular Documentation Reference Guide
  and AsciiDoc quick reference)
- The Chicago Manual of Style; Merriam-Webster
