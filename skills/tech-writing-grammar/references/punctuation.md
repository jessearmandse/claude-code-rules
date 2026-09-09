# Punctuation

Every punctuation mark, in the order you reach questions about them. For grammar
and word choice see `tech-writing-grammar`; for capitalization inside lists,
tables, and headings see that skill's capitalization section.

## Serial comma

Always, before the final `and` or `or`.

- Recommended: Locations are divided into zones, regions, and multi-regions.

## Other commas

- After an introductory word or phrase: "Finally, only groups that contain
  parameters appear." "Based on the requirements of your game, you can..."
- Before a coordinating conjunction (`and`, `but`, `or`, `nor`, `for`, `so`,
  `yet`) joining two independent clauses, unless both are very short. "The
  libraries make feed creation easier, and they ensure that only valid feeds are
  produced." But: "Type your ID and click **OK**."
- Between an independent and a dependent clause joined by a conjunction, only
  if the sentence could be misread. "Direct-access flags are plain variables and
  can be read directly" needs no comma; "The manager acknowledged the last team
  member who entered the room, and started the meeting" does.
- Before `which` starting a nonrestrictive clause.
- After a conjunctive adverb (`however`, `otherwise`, `therefore`), with a
  semicolon, period, or dash before it: "The variable must have a value;
  otherwise, the server returns an error."
- Not before `because`, unless it starts a nonrestrictive clause.

## Colons

A colon says closely-related information follows. The text before it must stand
alone as a complete sentence.

- Recommended: The fields are defined as follows:
- Not recommended: The fields are:

Lowercase the first word after a colon, with the exceptions listed under
Capitalization.

## Semicolons

Avoid. Three cases justify one:

- Joining two closely related independent clauses where a period or comma is
  weaker: "You can test compatibility by computing the centroid; if it is on the
  opposite side of the planet, reverse the order of your vertices."
- Before a conjunctive adverb or phrase joining independent clauses: "...below
  the Main Camera; therefore, only the stereo cameras are affected."
- Separating long or complex series items that contain their own punctuation.

## Em dashes

Use an em dash for a break in the flow of a sentence—no space before or after
it. `&mdash;` in HTML; Option+Shift+hyphen on macOS; Alt+0151 on Windows.

**Never use an en dash.** Use a hyphen or the word `to` instead. Never use a
hyphen or double hyphen in place of an em dash.

**Never use a dash to separate an item from its description** in a list. Use a
colon or a period, or a real description list (`<dl>`).

- Recommended: Example: This is an example. / Appendix A: My first appendix
- Not recommended: Example—This is an example. / Appendix A—My first appendix

## Hyphens

Full rules in [hyphens-and-compounds.md](hyphens-and-compounds.md).
The short version:

- No hyphen between a prefix and a noun: `infrastructure`, `metadata`,
  `preprocessing`, `semiconductor`. Exceptions: `self-`, `cross-`, a capitalized
  or numeric root (`non-Google`, `post-2000`), readability (`de-energize`,
  `re-sign`), an already-hyphenated root, and document consistency.
- Compound nouns default to closed: `webpage`, `hostname`, `tradeoff`,
  `workaround`.
- Hyphenate a compound modifier **before** a noun when it helps: `a
  well-designed app`, `Android-specific techniques`, `a 64-bit system`. Don't
  hyphenate after a verb: "The app is well designed."
- Never hyphenate an `-ly` adverb: `publicly available implementations`.
- Number ranges take a hyphen with no spaces: `8-20 files`. Never mix a hyphen
  with `from`/`to`.
- Never a space either side of a hyphen, except after a suspended hyphen:
  `one-, two-, or three-hour intervals`.

## Parentheses

Some readers skip anything in parentheses, so don't put important information
there. Consider commas, dashes, semicolons, or a second sentence instead. Keep
parenthetical asides short.

A standalone sentence inside parentheses keeps its period inside. Otherwise the
period goes outside.

Prefer an em dash for a trailing example: "Enter a name for the instance—for
example, `my-instance-99`." Never use parentheses for optional plurals.

## Periods and end punctuation

End every complete sentence with a period, unless it's a question. Lists are the
exception—see `tech-writing-structure`.

- One space between sentences.
- No period at the end of a heading.
- Periods go inside quotation marks, even when not part of the quoted material.
  If the quoted material ends in `?` or `!`, no period.
- A period after a closing parenthesis, unless the parentheses contain a
  complete sentence.
- Avoid a period immediately after a URL—it looks like part of the URL. Keep
  URLs out of running text, move them off the end of the sentence, or put them
  on their own line with no period.
- A period for the decimal point.

**Exclamation points.** Avoid. Never in concept or reference docs; avoid in
procedures (use a period: "The VM is created."); acceptable in blog posts, but
not in every paragraph; acceptable when required by code syntax (`!=`), when
part of a literal error string, or to mark a milestone in a tutorial
("Congratulations! You've completed the setup."). In Japanese and Korean they
can read as shouting.

## Quotation marks

Straight marks only, never curly. Technical writing barely uses them—see the
text-formatting summary in `tech-writing`.

Commas and periods go inside. Exception: when the quoted material is a literal
string, keep other punctuation outside so nothing extraneous lands inside the
string—though code font is usually better than quoting a literal at all.

- Recommended: If you enter `escape`, the program crashes.
- Acceptable: If you enter "escape", the program crashes.
- Not recommended: If you enter "escape," the program crashes.

Single quotation marks only for a quote inside a quote, or in code in a language
that uses them.

## Ellipses

Avoid. Never as suspension points. Strip them from UI labels you're
documenting—a button reading `Save ...` is documented as "click **Save**."

Acceptable inside quoted text to mark an omission, except at the beginning or
end. Three separate periods, not the ellipsis character, with a space either side
unless punctuation immediately follows. If the omitted material spans a sentence
boundary, use four dots.

For omitted lines of command output, use `...` on its own line. For omitted code
in a sample, use a comment in the language of the sample.

## Slashes

Avoid, except in code.

- Never in dates.
- Never to separate alternatives: "developed **or** hosted," not
  "developed/hosted"; "five or six times," not "5/6 times."
- Avoid `and/or`. Usually `and` implies `or`: "You can view and edit your own
  data." When both really matter: "You can export raw events, processed events,
  or both."
- Forward slashes in paths and URLs (backslashes for Windows paths). Break a
  long URL immediately after a slash; never insert a hyphen to break it.
- Never in fractions—`3/4` could mean three-quarters or "4 as an alternative
  to 3." Use `0.75`, `75%`, or the fraction character.
- Never in abbreviations: `care of`, not `c/o`.
