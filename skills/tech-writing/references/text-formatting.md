# Text-formatting summary

Which typographic treatment a piece of text gets, with HTML and Markdown
equivalents. This file owns bold, italic, underline, and font styling.

Three neighbouring subjects are owned elsewhere — go there rather than
guessing from the summary table in `tech-writing`:

| Subject | Owner |
| --- | --- |
| Code font, UI elements, placeholders, semantic tagging, HTML vs. Markdown | `tech-writing-code-ui` |
| Capitalization and sentence case | `tech-writing-grammar` |
| Quotation marks and all other punctuation | `tech-writing-grammar`, `references/punctuation.md` |

## Bold

| Markup | HTML `<b>` / Markdown `**` |
| --- | --- |

Use bold **only** for:

- UI element names. See `tech-writing-code-ui`.
- Run-in headings, including the label at the start of a notice
  (`**Note:**`, `**Caution:**`).

In Markdown, `__` also renders bold but is hard to distinguish from `_` in a
text editor. Use `**`.

Don't bold a product or feature name unless it names an element on the page,
such as a window title or button label.

If a UI element also meets the requirements for code font, use both: "In the
**Network** list, select **`my-net-2`**."

## Italic

| Markup | HTML `<i>` / Markdown `_` |
| --- | --- |

Use italics sparingly, for:

- A term you are defining on first mention: "A *Clos network* is a kind of
  multistage circuit switching network." Don't use bold or quotation marks for
  this.
- Words as words: "Don't use *&* (ampersand) as a conjunction. Use the word
  *and* instead." "To form a possessive of a singular noun, add *'s* to the end
  of the word."
- Both the spelled-out term and its abbreviation on first mention:
  "Establish *Border Gateway Protocol* (*BGP*) sessions..."
- Mathematical variables: *x* + *y* = 3. Never italicize operators.
- Version variables: version 1.4.*x*.
- Titles of full-length works—books, movies, web series—unless the title is
  part of a link.
- Emphasis, when the words can't carry it alone. Use italics, not bold, and not
  underline.

In HTML, `<em>` means semantic emphasis and `<i>` means non-emphasis
italics—they render the same but mean different things. Markdown has no semantic
tagging, so `_` covers both.

Prefer `_` over `*` in Markdown so humans can distinguish italics from bold in
the source.

## Underline

Link text only. Never underline anything else, and don't underline non-link
text.

## Code font

Markup: HTML `<code>` / Markdown backticks; blocks: `<pre>` / code fence.

Never override font styles inline, and never use a monospace font manually
where semantic markup exists. *What* goes in code font is a long list owned by
`tech-writing-code-ui`.

## Font type, size, and color

Never override the site's global styles. Use semantic HTML or Markdown to
control appearance.

## Other punctuation conventions

- Don't use `&` as a conjunction or shorthand for `and`, including in headings
  and navigation. Exception: referring to a UI element or menu whose own label
  uses `&`.
- Put quotation marks and end punctuation **outside** link text:
  `For more information, see <a href="#test">Test your code</a>.`
- Em dash, no spaces around it. Never an en dash, never a hyphen or double
  hyphen standing in for a dash.

## Markdown versus HTML

Owned by `tech-writing-code-ui`. One consequence belongs here: inside a
Markdown code fence you can't apply bold or italic, so placeholders in fenced
blocks are plain uppercase text.
