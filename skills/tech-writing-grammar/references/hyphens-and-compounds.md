# Hyphens and compound words

Hyphenation is the most judgment-heavy area of the style guide, because it
depends on three things at once:

- **Location.** Does the term precede a noun, or follow a verb?
- **Readability.** Is the phrase ambiguous without a hyphen?
- **Convention.** Some terms are always or never hyphenated regardless of the
  other two.

When unsure, check in this order:

1. The documentation set you're editing. An established convention wins.
2. The word list (`references/word-list.md`).
3. Merriam-Webster. If several spellings are listed, use the first.

Never use a hyphen (`-`) or double hyphen (`--`) in place of an em dash (`-`).

## Prefixes

Default: no hyphen between a prefix and the main noun.

- `infrastructure`, `megabyte`, `metadata`, `preprocessing`, `pseudocode`,
  `semiconductor`

Add a hyphen when:

- The prefix is `self` or `cross`: `self-managing`, `cross-region`
- The root is capitalized or numeric: `non-Google`, `post-2000`
- It prevents a misreading: `de-energize`, `intra-index`, `re-mark`, `re-sign`
- The root already contains hyphens or spaces: `un-Google-like`,
  `non-twentieth-century`
- Consistency within the document requires it: `pre-processing`,
  `post-processing`

### The `non` prefix

`non` follows the same rules but forms hard-to-parse words easily, so it is
hyphenated more often than not. Use judgment and stay consistent within the
document.

- Closed: `noncurrent`, `nonempty`, `noninteractive`, `nonpublic`
- Hyphenated: `non-existence`, `non-integer`, `non-key`, `non-managed`,
  `non-negative`
- Always hyphenate before a hyphenated compound: `non-KSA-based`,
  `non-self-sustaining`

## Compound nouns

Default to the closed (one-word) form. If Merriam-Webster shows a two-word or
hyphenated form but the closed form dominates in your context, use the closed
form—compounds trend that way over time.

- `webpage`, `hostname`, `tradeoff`, `workaround`

The word list carries exceptions for well-established hyphenated or spaced
terms, such as `multi-region` and `style sheet`. Some words are treated
differently as noun, verb, and adjective.

Hyphenate multiplied units of measurement: `5 vCPU-hours`, `40 person-hours`.

## Compound modifiers before a noun

Hyphenate when it helps the reader. This is subjective, but except for the
exceptions below it is almost never wrong to hyphenate a compound before a noun.

- `A well-designed app`
- `Android-specific techniques`

Hyphenate after `more` or `most` when needed to clarify what they modify:

- `The most common scenario` (no hyphen needed)
- `Edge locations with more-reliable internet links`

Avoid compound modifiers longer than two words. Move words after the noun
instead. If you must, hyphenate between each word.

- Recommended: `test cases that are specific to the 2023 edition`
- Recommended: `cross-data-center replication`
- Not recommended: `edition-2023-specific test cases`

### Numbers and units

Hyphenate a number and a **spelled-out** unit that together modify a noun:

- `a 64-bit system`, `100,000-byte files`, `a five-minute wait`

Don't hyphenate an **abbreviated** unit unless clarity demands it. Use a
non-breaking space instead:

- `200&nbsp;GB disk` renders as `200 GB disk`
- `50&nbsp;Mbps connection` renders as `50 Mbps connection`

### Exceptions

Never hyphenate an adverb ending in `-ly`, unless clarity demands it:

- Recommended: `Publicly available implementations`
- Not recommended: `Publicly-available implementations`

Don't hyphenate compounds that are conventionally open. Check the word list or
the surrounding documentation:

- `A managed instance group (MIG)`
- `A machine learning model`

## Compound terms after a verb

Default: no hyphen.

- The app is well designed.
- The logs are written in real time.
- The product supports high availability.
- The app uses techniques that are Android specific.
- Customers can use the utility as is.
- Get profile information for the currently authorized user.

### Exceptions

Some compounds are always hyphenated, even after a verb. Check the word list,
then Merriam-Webster, then the surrounding documentation.

- You can deploy the app `on-premises`.
- The docs describe how to create an `add-on`.
- The utility works with apps that are `cloud-based` and `cloud-adjacent`.
- This page is `customer-facing`.
- The app is designed to be `user-friendly`.
- The goal is to produce an experience that's `game-like`.

## Ranges of numbers

Use a hyphen with no spaces, never an en dash (`&ndash;`):

- `8-20 files`, `5-10 minutes`, `2012-2016`

If a hyphen creates ambiguity, use words—and don't mix the two:

- Recommended: `from 8 to 20 files`
- Not recommended: `from 8-20 files`

When the range includes units, repeat the unit and use `to` instead of a hyphen,
because a hyphen can read as a minus sign:

- Recommended: `-40 °C to 85 °C`
- Not recommended: `-40-85 °C`

## Spaces around hyphens

Never a space on either side of a hyphen. The one exception is a suspended
hyphen, which may take a space after but never before.

## Suspended hyphens

When two or more compound modifiers share a base, keep the hyphens and drop the
base from all but the last:

- You can set up the system to scan for new files at one- or two-hour intervals.
- ...at one-, two-, or three-hour intervals.
