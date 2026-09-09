---
name: tech-writing-code-ui
description: Document code, commands, and interfaces: code font vs bold vs plain, naming UI elements (dialogs, menus, buttons, checkboxes, keyboard keys), CLI syntax and command output, placeholders, code samples, API reference comments, HTML vs Markdown, and naming products, files, and example data. Companion to the tech-writing skill.
license: MIT
metadata:
  source: Google developer documentation style guide (https://developers.google.com/style)
  retrieved: 2026-08-19
---

# Code, Interfaces, and Naming

Everything that touches software: code font, UI elements, commands,
placeholders, code samples, API reference text, markup choices, and the names
and example data you put in documentation.

For voice and tone see `tech-writing`; for grammar and punctuation see
`tech-writing-grammar`; for procedures and lists see `tech-writing-structure`.

## The three formatting buckets

| Bucket | Formatting | Contents |
| --- | --- | --- |
| Code | `code font` | Anything the reader types verbatim or that names a code entity |
| UI | **bold** | Any on-screen element with a visible name |
| Prose | plain | Product names, service names, organizations, domain names, URLs the reader opens in a browser |

An element can be both: a UI item that meets the code-font criteria gets **both**
code font and bold—"In the **Network** list, select **`my-net-2`**."

### In code font

Attribute names and values; class names; command output; command-line utility
names (`gcloud`, `kubectl`); data types; database rows and columns; defined
constants; DNS record types; HTML and XML element names (without angle brackets);
enum names; environment variables; filenames, extensions, and paths; folders and
directories; HTTP content-type values; HTTP status codes; HTTP verbs; IAM role
names; IP addresses; language keywords; method and function names; namespace
aliases; package names; placeholder variables; port numbers; query parameter
names and values; strings such as URLs or domain names used inside commands and
code; text the reader types; UI elements rendered from previously entered text.

Full table with examples: [references/code-font.md](references/code-font.md).

### Not in code font

Domain names in prose; names of products, services, and organizations; URLs the
reader is meant to open in a browser—though a descriptive link is better than
an exposed URL.

### Sometimes

- **Boolean values.** Code font for the literal value ("returns `true`"); plain
  text when describing the evaluation of a condition ("If true, validates the SSL
  certificate").
- **Command-line utility names** that share a name with the product: code font
  for the command, plain text for the project—"the options for the `curl`
  command are explained on the curl project website."
- **Email addresses.** Code font as computer input or output ("enter `alex`, not
  `alex@example.com`"); plain text and linked as a way to contact someone ("For
  help, contact support@example.com").

### Grammatical treatment of code elements

Never inflect a code element and never use one as an English verb or noun. Add a
noun after the code item and inflect that.

| Recommended | Not recommended |
| --- | --- |
| The `ADDRESS` constant's value is defined in the `settings.h` file. | `ADDRESS`'s value is defined in `settings.h`. |
| To add the data, send a `POST` request. | `POST` the data. |
| You can't call the `close` method for a file before you call `open`. | `Close`ing the file requires you to have `open`ed it first. |
| Takes an array of `INT64` values and returns `BYTES` values. | Takes an ARRAY of INT64 and returns BYTES. |

Also: never form a possessive from a code item, and never pluralize a class
name—`Intent` objects, not `Intent`s.

### Method names and status codes

Omit the class name when referring to a method, unless it prevents ambiguity:
"call its `get` method", not "call its `animal.get` method".

HTTP status codes: `an HTTP 400 Bad Request status code`, with the number and
name in code font. Call it a *status code*, never a response code or error code.
Ranges use `Nxx` (`an HTTP 2xx or 400 status code`) or an explicit range (`an
HTTP status code in the 200-299 range`), with the numbers in code font.

## UI elements

**Bold** for the name of any element with a visible name: buttons, menus,
dialogs, windows, list items. Use `<b>` in HTML, not `<strong>`—`b` marks text
you want to draw visual attention to, `strong` marks importance. Never use code
font for a UI element unless it also meets the code-font criteria.

Don't bold a product or feature name unless it names an element on the page.

- Recommended: In the **New project** window, select the **New activity**
  checkbox, and then click **Next**.
- Not recommended: In the New Project window, select "New Activity", and then
  click the "Next" button.

**Focus on the task, not the widget,** when practical: "Refresh the page" and
"Expand the **Advanced options** section" future-proof better than clicking
instructions. But when the point of the procedure is to guide the reader through
the page, or the UI isn't obvious, name the elements: "Click **Refresh**."

**Capitalization.** Match the on-screen label. If labels are all uppercase or
inconsistently cased, use sentence case for all of them: "Click **Refresh**", not
"Click **REFRESH**".

**Never use a UI element as a verb or noun:**

| Recommended | Not recommended |
| --- | --- |
| In the **Name** field, enter an account name. | Name the account. |
| To save the settings, click **Save**. | Save the settings. |
| In the **Service account ID** field, enter a name. | Specify a **Service account ID**. |

**Provide context** when you name an element outside a procedure: "in the
**Current jobs** section of the service console", not just "in the **Current
jobs** section".

Full terminology—window, page, dialog, pane, section, menu, navigation menu,
toolbar, button, icon, tab, text box, list box, combo box, spin box, checkbox,
radio button, expander arrow, toggle—plus the preposition table and the
keyboard-key rules: [references/ui-elements.md](references/ui-elements.md).

Quick reference:

- **Prepositions:** `in` dialogs, fields, lists, menus, panes, windows; `on`
  pages, tabs, toolbars.
- **Verbs:** click, choose, drag, enable, enter, type, go to, hold the pointer
  over, press, select, tap, turn on, turn off. The distinctions that matter:

  | Verb | Use for |
  | --- | --- |
  | `choose` | A command in a menu. "Choose **File > Copy**." |
  | `select` | Picking among objects—icons, radio buttons, checkboxes—or highlighting text. "Select the **Shadow** checkbox." |
  | `click` / `tap` | The physical act. Never `click on` or `tap on`. Never `click the mouse`—that's `press and release`. |
  | `enter` | Putting information into a field by any method: typing, pasting, dragging. "In the **Name** field, enter `test-db`." |
  | `type` | Only the act of pressing keys. |
  | `press` | A key or key combination. |

  Apple draws the `choose`/`select` line hardest; Red Hat and Google both
  prefer `enter` over `type` and `input`. A checkbox is `selected` or not—Google
  says `clear` it, Apple says `deselect` it and calls the state `unselected`;
  both reject `checked`/`unchecked` as ambiguous. Don't use `disable` for turning
  a feature off; use `turn off` or `deselect`.
- **Menu paths:** `**View&nbsp;<span aria-label="and then">></span> Tools**`—a
  non-breaking space before each bracket, one bold span around the whole
  sequence, and `aria-label` so screen readers don't say "greater than". Menu
  items only; never mix element types in one path.
- **Keyboard keys:** `<kbd>Control+C</kbd>`. Uppercase letter keys. Spell out
  modifier names, never symbols. macOS shortcut in parentheses after the
  Windows/Linux one: "press **Control+C** (or **Command+C** on macOS)".
- **Icons:** name the button as its tooltip reads and put the icon before the
  name. Never "click the icon" or "the hamburger icon".
- **Ellipses in labels:** drop them. `Save ...` is documented as **Save**.
- **No directional language.** If an element is hard to find, use its icon and
  label, add context, or add a screenshot.

## Commands

Full detail: [references/commands-and-placeholders.md](references/commands-and-placeholders.md).

- Link to the command reference in the text that introduces the command.
- Use as few optional arguments as possible; let the reference carry the full
  list.
- **Make command examples click-to-copy-safe.** Square brackets, braces, pipes,
  and ellipses break a pasted command. Keep them out of copyable blocks—instead
  remove the optional arguments, use one block per option, split options
  into separate tasks, or warn the reader when you must include them.
- Blocks: `<pre>` in HTML, a code fence in Markdown.
- Break lines over 80 characters before a hyphen, double hyphen, underscore, or
  quotation mark; indent continuation lines by four spaces. Every line except the
  last needs the continuation character—` \` on Linux and Cloud Shell, ` ^` on
  Windows.
- Follow the command with an explanation of its placeholders.
- Prompt symbols: start each line of a multi-line input block with the prompt.
  Never show the current directory before the prompt, but do add a new prompt
  indicator when the context changes (local to remote, for example). Optional for
  a single-line command, but be consistent within a document.
- Separate code blocks for input and output.
- Syntax markers: `[]` optional, `{a|b}` mutually exclusive, `...` repeatable.
- Introduce output with "The output is similar to the following:" or "The output
  is the following:". Show output only when it adds value—a value to copy or
  verify. Mark omitted output lines with `...` on its own line.

## Placeholders

**The format is guide-specific—check which one governs before you pick.**

| Guide | Format | Example |
| --- | --- | --- |
| Google | `UPPER_SNAKE_CASE` in `<var>` | `INSTANCE_NAME` |
| Apple | camelCase in *italics* | *volumeName* |
| Red Hat | angle brackets, lowercase, underscores | `<value_name>` |

All three agree on the rest: use a descriptive name, never `foo`/`bar`/`baz`,
never use a placeholder as an ordinary English noun ("Replace *volumeName* with a
name"—not "The *volumeName* can be up to 12 characters"), and explain it on
first use. Apple adds that in a syntax description the enclosing brackets stay in
regular text font while the literals stay in code font.

Under Google's default:

- `UPPER_SNAKE_CASE`: `PROJECT_ID`, `API_NAME`. Never `api-name`, `apiName`, or
  `API name`.
- No possessive adjectives: not `MY_API_NAME`, not `YOUR_API_NAME`.
- Avoid a bare `x` or a run of `x`s, except where it's the standard (HTTP status
  code ranges).
- HTML: `<code><var>PLACEHOLDER_NAME</var></code>` inline and inside `<pre>`.
  Markdown: `` *`PLACEHOLDER_NAME`* ``. Inside a Markdown code fence, plain
  uppercase—no formatting is possible there. Keep brackets, braces, and
  ellipses outside the `var` element.
- **Explain every placeholder on first use.** One placeholder: "Replace
  `BUILD_ID` with the ID of the `WORKING` build that you copied in the preceding
  step." Two or more: introduce a list with "Replace the following:", in the
  order they appear in the command, each item `` `PLACEHOLDER`: description ``
  starting lowercase.
- In example output, introduce the list with "This output includes the following
  values:".

## Code samples

- Follow the language's style guide for indentation—usually two spaces, never
  tabs.
- **Line length is language-dependent.** House override: the 80-character limit
  applies to HTML, CSS, and scripting languages. Verbose languages—Swift, Java,
  Kotlin, C#—need more room, and wrapping them at 80 to satisfy a style rule
  hurts readability more than a long line does. Don't break a declaration or a
  method signature just to hit a number:

  ```java
  public void onRequestPermissionsResult(int requestCode, @NonNull String[] permissions, @NonNull int[] grantResults) {
    permissionsManager.onRequestPermissionsResult(requestCode, permissions, grantResults);
  }
  ```

  Do wrap when readers are likely to have narrow windows or to print the page, and
  do keep prose and markup at 80.
- `<pre>` in HTML; in Markdown, indent every line by four spaces or use a fence.
- Mark omitted code with a comment in the sample's language—never `...` or `…`.
  A block with an omission shouldn't be click-to-copy.
- Precede a sample with an introductory sentence or paragraph. Colon if the
  sample follows immediately; period if other material comes between, or if the
  introduction's last sentence isn't about the sample.

## API reference comments

Describe every class, interface, and struct; every constant, field, enum, and
typedef; and every method, including each parameter, the return value, and
exceptions thrown. Phrase method descriptions as what the method does
(`Creates`, `Returns`), not what the developer does with it.

Full conventions—first-sentence rules, boolean parameter phrasing, return
values, exceptions, deprecations:
[references/api-reference.md](references/api-reference.md).

## HTML, Markdown, and semantic tagging

Either markup language is fine; Markdown is easier to read in source, HTML is
more expressive. Follow whatever your team or template already uses.

**Use elements for their meaning, not their appearance:**

- `<em>` means emphasis; use `<i>` for non-emphasis italics.
- `<strong>` means strong importance; use `<b>` for bold without importance.
- `<cite>` for the title of a standalone work.
- `<br>` is only for line breaks that are part of the content, such as a poem or
  an address—never for spacing. Use `<p>` and CSS.
- Never use heading elements for visual styling, and never use frames or tables
  for layout. Use the site's CSS.

**Source formatting** follows Google's HTML/CSS style guide, except that optional
elements are not omitted:

- Spaces, never tabs. Two spaces per indentation level.
- Lowercase elements and attributes.
- No trailing whitespace, except where Markdown requires it.
- Break lines at 80 characters, except: `meta` element content must be on one
  line, and a URL in an `href` can't be broken—put a long URL on its own line
  with the `href` attribute.
- Break `<pre>` content at 80 characters, but never in a way that changes the
  meaning of the code. Match an older file's existing line length rather than
  reformatting it.

## Names and example data

Full detail: [references/naming-and-examples.md](references/naming-and-examples.md).

**Product and feature names.** Follow the official capitalization of every brand,
company, product, service, and community-defined term—including a name that
starts lowercase (`macOS`), though it's better to rewrite so it isn't the first
word. Feature names are generally lowercase unless officially capitalized. Use
the full trademarked name; don't abbreviate except to match a UI label. Don't put
`the` before a product name unless the name modifies something else; do use `the`
before tool and API names. Never use a product or feature name as a verb, and
never form its possessive or plural.

**Trademarks.** Follow the owner's usage guidelines. Use a trademark only as a
modifier of a noun, never as a noun itself, never as a verb, and never
pluralized or possessive: "use a Chromebook notebook computer", not "use a
Chromebook".

**Filenames.** Lowercase, hyphens not underscores (search engines read hyphens as
word breaks), standard ASCII alphanumerics only, never generic names like
`document1.html`. Underscores are acceptable only to stay consistent with an
existing directory. Refer to a file in code font with the word `file` after it:
"the `build.sh` file". Never use a file type as a verb ("Extract a zip file", not
"Unzip"). Refer to a type by its formal name, not its extension: "a PNG file",
not "a `.png` file".

**Example data.** Never real domain names, email addresses, phone numbers, IP
addresses, people's names, project names, or credit card numbers.

- Domains: `example.com`, `example.org`, `example.net`, or Google's
  documentation domains (`altostrat.com`, `examplepetstore.com`,
  `cymbalgroup.com`).
- People: draw given names from the guide's list (Alex, Amal, Ariel, Bola,
  Charlie, Cruz, Dana, Hao, Izumi, Jie, Kai, Kiran, Lucian, Mahan, Noam, Nur,
  Quinn, Raha, Rosario, Sasha, Tal, Taylor, Yuri, and others). Surnames are an
  initial: `Quinn N.` Use `they`/`their`. Don't use Alice and Bob unless the
  specification you're documenting does.
- Companies: `Example Organization`.
- Phone numbers: `800-555-0100` through `800-555-0199`.
- IPv4: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`. IPv6:
  `2001:db8::/32`.
- Project names: meaningful and applicable to the reader's
  environment—`staging`, `frontend-development`, `production-1`. Never `foo`,
  `bar`, `baz`.

## References

- [references/code-font.md](references/code-font.md)—the full code-font
  inventory with examples
- [references/ui-elements.md](references/ui-elements.md)—UI terminology,
  prepositions, verbs, icons, keyboard keys
-
  [references/commands-and-placeholders.md](references/commands-and-placeholders.md)—CLI
  syntax, click-to-copy rules, output, placeholder explanations, Linux and
  gcloud terminology
- [references/api-reference.md](references/api-reference.md)—API reference
  comment conventions
- [references/naming-and-examples.md](references/naming-and-examples.md)—product
  names, trademarks, filenames, example domains and data
