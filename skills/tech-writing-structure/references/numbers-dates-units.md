# Numbers, dates, times, units, and mathematical notation

## Numbers as words

Spell out:

- **Zero through nine**, except where noted below: `two-day total`, `four
  options`, `five minutes`, `nine developers`.
- **A number that starts a sentence**: "Fifteen directories are created." Often
  it's better to rearrange: "In general, avoid sending files larger than 164 MB
  as attachments," not "164 MB is generally considered too large...". A
  four-digit year may start a sentence, though it isn't ideal.
- **A number immediately followed by a numeral**: "This procedure creates fifteen
  100,000-byte files." But: "This procedure creates 15 of the 100,000-byte
  files."
- **Indefinite and casual numbers**: "You can specify thousands of
  combinations." "The API might return a list of a million songs." Precise
  numbers take numerals.

Spell out all **ordinals**: `first`, `fifth`, `twelfth`, `forty-third`—never
`1st`, `5th`, `43rd`.

Use a non-breaking space between a number and its noun when they must stay on
one line.

## Numbers as numerals

Use numerals for **10 and greater**: `24 hours`, `18 years old`, `27 minutes`,
`728 shipments`, `18,000,000 users`, `102 degrees`.

Always use numerals, even below 10, for:

- Version numbers: `version 3`
- Technical quantities—memory, disk space, query counts, usage limits: `6
  queries per second`, `50 Mbps`, `128 bits`
- Page numbers, chapter numbers, section numbers
- Step numbers (avoid referring to step numbers at all when you can)
- Prices
- Numbers without units, as in mathematical expressions
- A number below 10 that appears in the same sentence as one above 9: "The menu
  contains 15 options but 6 of them are deselected."
- Negative numbers
- Most fractions
- Percentages
- Dimensions
- Numbers containing a decimal point. Decimals are plural even at or below 1.0:
  `1.0 inches`. Put a leading zero on values below one: `0.3 inches`.
- Measurements: `8 pixels`
- Numbers in a range

Avoid **Roman numerals**; Arabic numerals scan more easily. Roman numerals are
acceptable for sub-steps in a numbered procedure.

## Fractions and percentages

Express fractions as decimals where possible: `0.75`. As words, hyphenate
numerator and denominator unless one is already hyphenated: `one and one-half`,
`two-fifths`, `five sixty-fourths`, `three seventy-fourths`.

Percentages use numerals and `%` with no space: `40%`. Spell both out when the
percentage starts a sentence: "Forty percent of the files".

## Commas, decimal points, and currency

Standard American formatting: commas separating groups of three digits in
numbers four digits or longer, counting left from the decimal point. No digit
separators to the right of the decimal. A period for the decimal point.

| Recommended | Not recommended |
| --- | --- |
| The limit is 1,532,784 bytes per day. | The limit is 1532784 bytes per day. |
| The API supports up to 2,000 vertices. | The API supports up to 2000 vertices. |
| $0.031611/vCPU hour | $0.031 611/vCPU hour |

Even four-digit numbers take a comma here, unlike some scientific writing, and a
comma is used instead of the SI thin space.

**Currency.** Make the country's currency clear—`$` covers US, Canadian,
Mexican, and other currencies. Use an indicator when ambiguity is possible:
`US$10`. For US dollars: `$` at the front, comma for thousands, period before
fractional currency, no punctuation or spaces to the right of the decimal.
`$10,000 in fees`, `$0.006653 per vCPU hour`.

## Dimensions and exponents

Dimensions use a lowercase `x` with no spaces: `192x192`, not `192 x 192`.

Exponents use standard mathematical notation with no space between base and
exponent, rendered with `<sup>`.

## Units of measurement

Put a non-breaking space (`&nbsp;`) between the number and the unit, in both
HTML and Markdown:

- `64&nbsp;GB`, `25&nbsp;mm`
- Not `64 GB` (breakable space), not `64GB`

No space for currency, percent, or degrees of an angle: `$10`, `£25`, `65%`,
`180°`.

Temperature: non-breaking space before the degree symbol, no space between the
symbol and the scale—`50&nbsp;&deg;C` renders as `50 °C`. Kelvin drops the
degree symbol: `300&nbsp;K`.

When a number and unit modify a noun, don't hyphenate an abbreviated unit:
`200&nbsp;GB disk`. Do hyphenate a spelled-out unit: `a 128-bit system`.

**Ranges.** Repeat the unit for each number and use `to`, not a hyphen—a hyphen
reads as a minus sign: `-40 °C to 85 °C`. "Unit" means symbols and abbreviations,
not nouns like `file`.

**Multiplied units** are hyphenated: `5 vCPU-hours`, `40 person-hours`.

**Thousands as `k`.** Acceptable in some contexts. No space between the number
and `k`, and add a noun so `k` isn't read as kilobytes: "you are limited to 55k
download operations and 20k upload operations per day."

**Rates.** Use `per` when space permits: `requests per day`, not
`requests/day`. A slash is acceptable in tight spaces such as small table cells.
Shorten `per` to `p` only in established abbreviations: `Gbps`, `MBps`—not
`Gb/s`.

**Decimal versus binary.** Match the technology you're documenting. Don't write
`MB` when you mean `MiB`.

| Decimal | Binary |
| --- | --- |
| kB (kilobyte, 1000 bytes) | KiB (kibibyte, 1024 bytes) |
| MB (megabyte, 1000² bytes) | MiB (mebibyte, 1024² bytes) |
| GB (gigabyte, 1000³ bytes) | GiB (gibibyte, 1024³ bytes) |

Units such as `MB`, `MiB`, `GB`, and `GiB` rarely need spelling out. Don't
pluralize an abbreviated unit: `64 GB`, never `64 GBs`.

## Times

- 12-hour clock, unless the UI, a command, or a code sample uses 24-hour
  time—then use 24-hour time consistently on the page.
- Exact times where possible; `noon` and `midnight` are fine.
- Ranges take a hyphen with no spaces: `5-10 minutes ago`.
- Capitalize `AM` and `PM`, with one space before: `3:45 PM`.
- Drop the minutes from round hours: `3 PM`.

**Time zones.** Avoid unless necessary. When needed: tell the reader if the time
is local (`10 AM your local time`); use the timestamp format from the UI when
one exists; spell out the region and add the UTC or GMT offset in
parentheses—`US and Canadian Pacific Standard Time (UTC-8)`. Never abbreviate
the zone name.
If an event's time doesn't shift for daylight saving, name the specific zone with
no UTC reference.

## Dates

Spell out months and days of the week; give the full four-digit year.

- `January 19, 2017`
- With the weekday: `Tuesday, April 27, 2021`—`DAY_OF_WEEK, MONTH DAY, YEAR`
- Month and year only, no comma: "She was hired in January 2017."

**Abbreviations.** Generally don't abbreviate. When space is tight—a heading or
table—three-letter abbreviations are acceptable: `Mon, Sep 3, 2018`.
Capitalize the first letter, no period. Abbreviate the whole date or none of it,
and apply the choice consistently across the documentation.

**Mid-sentence.** A `MONTH DAY, YEAR` date takes a comma after the year: "The
January 19, 2017, release of ...". A month-and-year date takes no comma: "The
January 2017 release of ...".

**Why words.** `04/05/09` means May 4, 2009 in the UK, April 5, 2009 in the US,
and May 9, 2004 in parts of the world that write the year first.

**Numeric only when forced:** `YYYY-MM-DD` with hyphens, per ISO
8601—`2017-04-15`. In a fictional example, pick a day greater than 12 so it
can't be
mistaken for a month.

**Date and time together:** date first. `2017-04-15 at 3 PM`, `May 4, 2009, at
6 PM`.

## Divisions of the year

Never refer to seasons—spring in the northern hemisphere is autumn in the
southern. Use the month, the quarter, or the temperature.

| Recommended | Not recommended |
| --- | --- |
| During warmer months, data centers face a higher risk of cooling failures. | During summer months... |
| In November and December, data centers experience higher traffic volume. | In winter... |
| Changes are released in October of each year. | Changes are released in the Fall of each year. |

## Phone numbers

**Examples only.** Use a US number in the reserved range `800-555-0100` through
`800-555-0199`. Never a real phone number.

Use a non-breaking hyphen (`&#8209;`) so the number doesn't wrap:
`415&#8209;555&#8209;0132`.

- North American (NANP): non-breaking hyphens between area code, exchange code,
  and number—`415-555-0132`.
- International: include country and area codes with a leading `+` and no
  space—`+1-415-555-0132`.
- Extensions: follow the number with the word `extension`—`415-555-0132,
  extension 987`.

## Mathematical notation

Use HTML entities rather than keyboard symbols, for accessibility and correct
rendering. `+`, `=`, and `/` may use their keyboard equivalents.

| Symbol | Markup | Meaning |
| --- | --- | --- |
| − | `&minus;` | Minus |
| × | `&times;` | Multiplication (or `&#8729;` dot operator, or `&#42;` asterisk operator to match a UI) |
| ≠ | `&ne;` | Not equal to |
| ± | `&plusmn;` | Plus-minus |
| ∓ | `&mnplus;` | Minus-plus |
| < | `&lt;` | Less than |
| > | `&gt;` | Greater than |
| ≈ | `&asymp;` | Approximately equal to |
| ≉ | `&nap;` | Not approximately equal to |
| ≅ | `&cong;` | Congruent to |
| ≤ | `&le;` | Less than or equal to |
| ≥ | `&ge;` | Greater than or equal to |
| ≡ | `&equiv;` | Identical to |
| ≢ | `&nequiv;` | Not identical to |
| √ | `&radic;` | Square root |
| ∑ | `&sum;` | Summation |

Never use a plain asterisk for multiplication in text. Omitting the symbol is
fine when unambiguous: `ab` instead of `a × b`.

**Operators.** Non-breaking space on both sides, within a single expression.
Never italicize an operator.

- HTML: `<i>a</i>&nbsp;&minus;&nbsp;<i>b</i>`
- Markdown: `_a_&nbsp;&minus;&nbsp;_b_`

**Variables.** Italicize them. `x ≠ y`, `xy`, `y`ᵢ.

**Expressions and equations.** Keep short ones inline, joined by non-breaking
spaces so they don't wrap. Move an expression to its own line when it causes an
awkward break.

**Exponents and subscripts.** `<sup>` and `<sub>`; never the caret (`2^3`). No
space between base and exponent.

**Notation versus words.** Notation may stand in for words in running
text—"Check whether `a > b`" beats "Check whether a is greater than b." But use
words
when notation would be ambiguous, ungrammatical, or hard to read: "The area is
calculated by multiplying the length by the width," not "by multiplying
*l* × *w*."

For complex or multiline equations, use a dedicated math renderer, a diagram, or
an image. Charts help most when comparing statistics or illustrating
percentages.

## Numerical concepts

Give numerical concepts real-world consequences. If a feature incurs fees, link
to the pricing calculator.
