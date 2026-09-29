# Cross-references and linking

Cross-references usually link to nonessential information that adds to the
reader's understanding. Used well they aid navigation; used carelessly they
disrupt it.

## Choose links selectively

Every link is a decision the reader has to make and a chance for them to leave
the page and lose their place. When you do link, pick the single most relevant
destination.

**Prefer context on the page** when the reader only needs to define a term,
understand a concept briefly, or follow a couple of steps. Linking out is right
when readers genuinely need another product's standards or documentation—don't
try to document someone else's product thoroughly, but do save the reader a trip
when a few sentences will do.

**Avoid duplicate links** to the same destination on a page. A second link is
acceptable when it targets a specific section of another page, when the page is
long and the links are far apart, or when the page has multiple entry points—a
procedure section and a troubleshooting section, for example.

**Link to the most relevant page, and the most relevant heading on it.** Avoid
several links that do the same job.

## Write descriptive link text

Effective link text improves accessibility and scannability: screen reader users
jump link to link without the words in between, and sighted readers scan for
links visually. Sometimes you have to rework the sentence to produce a good
phrase.

Use one of two forms:

**The exact page title or heading.** Capitalize as in the source, except that a
title from a document following this guide is referenced in sentence case even
if the original used title case—so the reference still matches once the title
is fixed. Keep the original capitalization of outside works.

- Recommended: For more information, see [Load balancing and scaling].

**A descriptive phrase**, capitalized as part of the sentence:

- Put important words at the start of the link text.
- Don't reuse the same link text for different targets in one document.
- Keep it short—never a full sentence or paragraph.

Recommended: You can use [Amazon EventBridge Scheduler and AWS Lambda] to manage
task scheduling on Amazon EC2.

Not recommended: See [this blog post].

### Avoid vague link text

Link text must make sense without the surrounding words. Never `this document`,
`this article`, `read this`, or `click here`.

### Avoid URLs as link text

Use the page title or a description instead.

- Recommended: `For more information about protocols, see <a href="...">HTTP/1.1 RFC</a>.`
- Not recommended: `See the HTTP/1.1 RFC at <a href="...">http://www.w3.org/...</a>.`

Exception: some legal documents, such as Terms of Service, may use URLs as link
text.

### Include abbreviations in link text

If the text includes an abbreviation in parentheses, put both the long form and
the abbreviation inside the link:
`Amazon Elastic Kubernetes Service (Amazon EKS)`.

### Link to commands

Include the description of the code element inside the link text, unless it reads
awkwardly.

- Recommended: run the [`aws ec2 run-instances` command] with the
  [`--instance-type` option].
- Not recommended: run the [`aws ec2 run-instances`] command with the
  [`--instance-type`] option.
- Recommended: This service supports the [`GET`, `HEAD`, and `OPTIONS` methods].
- Not recommended: This service supports the [`GET` method], [`HEAD` method], and
  [`OPTIONS` method].

## Link introductions

For a cross-reference in its own sentence, use consistent phrasing: "For more
information, see..." or "For more information about..., see...".

Add the "about..." clause whenever the link text or context doesn't make clear
why the reader would follow it. Use `about`, never `on`. Use `see`, not `refer
to`.

- Recommended: For more information about task scheduling, see [Reliable task
  scheduling on Amazon EC2].
- Not recommended: For more information on indexes, see [Manage indexes].

Make the explanation specific without repeating the link text.

## Explain unexpected link behavior

- **Downloads and mailto links.** Say so in the link text and name the file type:
  "For more information, [download the security features PDF]."
  `<a href="mailto:support@example.com">send email to Technical Support</a>`
- **Same-page links.** Tell the reader: "see the [Write descriptive link text]
  section of this document."
- **Sections on another page.** Use the same wording and formatting as a normal
  cross-reference. If the target section's title matches one on the current page,
  add context: "see [Install libraries] in "Building new audiences based on
  existing customer lifetime value.""

## Open links in the current tab

Never force a new tab or window—let the reader decide. In the rare case that a
link must open a new tab, say so in the link text: `<a href="/style/accessibility"
target="_blank">Accessible content (opens in a new tab)</a>`.

## Don't use external link icons

Don't use an icon to signal that a link leaves the site. If it matters, mention
it in the text: "see the Wikipedia page about [OS-level virtualization]."

## Punctuation, quotation marks, and italics

Keep punctuation immediately before or after a link **outside** the link tags:

- Recommended: `For more information, see <a href="#Test">Test your code</a>.`
- Not recommended: `For more information, see <a href="#Test">Test your code.</a>`

Never put link text in quotation marks. When a cross-reference **isn't** a link:

- Quotation marks for a document section, a short work, or part of a series: "For
  more information, see "Describing system versions" in the following section."
- Italics for a full-length work: "...see *The Chicago Manual of Style*."

## Navigation

Avoid linking outside the documentation set from a table of contents. Put the
link on a page instead. If you must, make it obvious that the reader is leaving
the set.

## Style link text

If you control the site CSS:

- Contrast link color against body text color.
- Underline link text, and don't underline anything else—a horizontal line cuts
  across the reader's vertical scan.
- Change the color of visited links, using color-blind-friendly choices.

## Headings as link targets

Many content management systems generate anchors from heading text
automatically. Add a custom anchor when you want a shorter one, when the section
is likely to be linked often, or when you're about to rename the heading—a
generated anchor changes with the text and breaks inbound links.

Anchor text: lowercase, hyphens between words.

### HTML

```html
<section id="introduction-to-everything">
  <h2>Introduction to everything</h2>
  ...
</section>
```

Also acceptable:

```html
<h2><a name="introduction-to-everything">Introduction to everything</a></h2>
<a name="introduction-to-everything"></a>
<h2 id="introduction-to-everything">Introduction to everything</h2>
```

### Markdown

```markdown
## Help conserve habitat for pollinators {: #help-conserve-habitat-for-pollinators }
## Help conserve habitat for pollinators {: #conserve-habitat }
## Help conserve habitat for pollinators {: id="conserve-habitat" }
```

### Renaming a heading

Keep the **old** ID as the custom anchor so existing links survive. Find it by
inspecting the published heading. Changing a heading from "Introduction to some
things" to "Introduction to everything" gives:

```markdown
## Introduction to everything {: #introduction-to-some-things }
```

Don't change an existing custom anchor unless it contains a term you need to
remove. If you do change one, update the links that use the old anchor—inbound
links still reach the page, but not the section.
