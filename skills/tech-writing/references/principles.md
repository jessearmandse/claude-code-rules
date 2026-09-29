# General principles

Minimalism, accessibility, global audience, and inclusive language in full. These
concerns are the reason behind most of the specific rules in the other
tech-writing skills.

## Write less: the five minimalism principles

Minimalism is the discipline of writing only what the reader needs to do their
job. It's the single most effective defence against bad documentation, because
most bad documentation is bad by addition—too much preamble, too much context,
too many words per idea. Red Hat's formulation:

1. **Customer focus and action orientation.** Know what the reader is trying to
   do and why. Minimize how much they have to wade through before reaching
   something they recognize as real work. Separate conceptual and background
   information from the procedural task, rather than interleaving them.
2. **Findability.** The content has to be discoverable by search and scannable
   once found. Short paragraphs, short sentences, lists where they fit,
   descriptive headings with the words a reader would search for.
3. **Titles and headings.** Clear, keyword-bearing, roughly 3-11 words. Too short
   and the reader can't tell what's in the section; too long and it's truncated
   in search results and harder to parse.
4. **Elimination of fluff.** Cut long introductions and unnecessary context.
   Shorten sentences that are long for no reason. If a paragraph could be deleted
   without loss, delete it.
5. **Error recovery, verification, and troubleshooting.** People make mistakes
   and need to confirm they succeeded. Include verification steps and the likely
   failure modes. This is the principle most often skipped and the one readers
   need most.

Principle 4 and principle 5 pull in opposite directions, and that's the point:
cut the words that serve the writer, keep the words that serve the reader when
something goes wrong.

### Watch for homographs

A homograph is spelled like another word but means something else. Two senses of
the same word close together makes a sentence briefly unparseable. Common
offenders in technical prose: *application*, *attribute*, *block*, *coordinates*,
*number*, *object*, *project*. Rewrite to separate them where you can do so
without changing the technical meaning. This is the same instinct as Google's
"use words in their primary sense."

## Write accessible documentation

Roughly 15% of the world's population has an accessibility need. Writing for
accessibility improves the document for everyone.

### General

- Don't use ableist language. See [Inclusive language](#write-inclusive-documentation).
- Make sure every part of the document—tabs, buttons, interactive elements—is
  reachable with a keyboard alone.
- Test with a screen reader. It is also a good way to self-edit.
- In HTML, use semantic tagging and prefer native elements over custom styles.
- Avoid unnecessary font formatting; screen readers announce text modifications
  explicitly.
- Don't force line breaks inside sentences or paragraphs. They break when the
  window is resized or text is enlarged.
- Avoid camel case and all caps. Some screen readers read capitals letter by
  letter, and some languages are unicase.
- Not all punctuation is read aloud. The meaning must survive without it, so
  avoid exclamation marks, question marks, and semicolons where you can.
- Don't use `&` for `and` in headings, text, navigation, or tables of contents.
  Exceptions: naming a UI element that uses `&`, table headings and diagram
  labels where space is tight, and `&` in code.
- If the product has specialized accessibility features, document them
  explicitly.

### Ease of reading

- Break up walls of text with paragraphs, headings, and lists.
- Fewer than 26 words per sentence.
- Define acronyms on first use, and again if they recur only rarely.
- Use parallel structures for similar things.
- Put the distinguishing, important information in the first sentence of a
  paragraph.
- No double negatives, no exceptions-to-exceptions.

  - Recommended: You can continue without a path.
  - Not recommended: A missing path won't prevent you from continuing.
- Left-align text. Never center or full-justify.

### Headings, links, lists

- Use a real heading hierarchy (`h1` then `h2` then `h3`); never skip a level,
  never use a heading element for visual styling, never leave a heading with no
  content under it. One `h1` per page.
- Link text must make sense read out of context—screen reader users jump from
  link to link. Never `click here` or `read this document`.
- Use `see` to refer to a link or cross-reference.
- Explain unexpected link behavior: downloads, new tabs, same-page jumps.
- Avoid adjacent links; separate them with a character.
- In a procedure, make each instruction its own list item.

### Images, video, tables, forms

- Every image needs an `alt` attribute. Use empty `alt=""` for decorative
  images. Never present new information only in an image, and never use an image
  of text, code, or terminal output.
- Prefer SVG over PNG—it stays sharp when zoomed.
- Provide captions, transcripts, or descriptions for audio and video, and make
  sure captions can be translated. No flickering or flashing elements.
- Introduce tables in the preceding text; not all screen readers pre-announce a
  table. Use `th` for the first row and first column only, add `scope` when
  there are both row and column headings, and use `headers` with unique IDs when
  there are multiple header rows. Never merge cells (`colspan`, `rowspan`).
  Avoid tables inside a numbered procedure.
- Introduce interactive elements (an expander, for example) in the preceding
  text.
- Label every form input with a `label` element placed outside the field. Error
  messages state what went wrong and how to fix it: "Name is a required field."
- Custom CSS: respect a 4.5:1 text contrast ratio; never use
  `visibility: hidden` or `display: none` for content; pair any mouseover event
  with focus and blur events; keep style ordering consistent with DOM reading
  order.

### Render checks

The document must convey everything it needs to without sound, with sound only,
without images, without color, with a keyboard only, under screen
magnification, and without punctuation.

Never use color, size, or position as the only carrier of information. If color
or outline thickness conveys state, change the text label too.

## Write for a global audience

Written in US English, read and machine-translated worldwide.

- **Localization** adapts a product for a country (currency, units).
  **Translation** converts language. **Internationalization** designs to
  minimize localization effort.
- Simple words: `start` not `commence`, `so` not `consequently`, `use` not
  `utilize` or `leverage`. A special sense is fine ("Amazon Aurora utilizes up
  to 100% of available CPU").
- One word for a phrase: `some` or `many`, not `a number of`.
- Short sentences. English is often shorter than its translations, so a
  long English sentence becomes a very long translated one.
- Avoid phrasal verbs. "This document uses the following terms," not "This
  document makes use of the following terms." Exceptions: `set up`, `log in`,
  `sign in`.
- At most two nouns modifying another noun. "A cloud-native DevSecOps pipeline
  in a hybrid environment," not "A hybrid cloud-native DevSecOps pipeline."
- Place `only` immediately before what it modifies: "Request only one token."
- Present tense, active voice, standard subject-verb-object order, main subject
  and verb near the start of the sentence, conditional clause first.
- Use words in their primary sense. Don't use one word as both noun and verb
  nearby. Watch `once`, `while`, `as`, `since`.
- Qualify technical keywords with a noun: "the `example.yaml` file," not
  "`example.yaml`."
- Repeat words when redundancy helps:

  | Recommended | Not recommended |
  | --- | --- |
  | If the VM has started and if you're able to connect... | If the VM has started and you're able to connect... |
  | IAM segmentation and network segmentation | IAM and network segmentation |
  | An egress rule whose action is `allow`, whose destination is `0.0.0.0/0`, and whose priority is the lowest | An egress rule whose action is `allow`, destination is `0.0.0.0/0`, and priority is the lowest |

- Keep helper words: `then`, `that`, `of`, `all of`.

  | Recommended | Not recommended |
  | --- | --- |
  | If the attribute key is not found, then the default value is returned. | If the attribute key is not found, the default value is returned. |
  | ...assumes that you have the following knowledge: | ...assumes you have the following knowledge: |
  | Identify all of the datasets. | Identify all the datasets. |
  | Start the profiler, and then run the app. | Start the profiler, then run the app. |

- Keep relative pronouns: "the rules **that** you previously defined."
- Define abbreviations. Clarify ambiguous antecedents by replacing the pronoun
  with the noun.
- Address the reader as `you`. Provide context; don't assume prior knowledge.
  Prefer telling the reader what they can do over what they can't.
- Consistent terminology, consistent capitalization, consistent typography,
  parallel list items, standardized phrases for recurring situations
  (introducing links, output, code samples).
- Unambiguous dates and times. No seasons—August isn't summer everywhere.
  No holidays, sports, or cultural practices unless globally known. No
  colloquialisms (`ballpark figure`, `back burner`, `hang in there`). No humor.
- Diverse example names. Use screenshots sparingly—images aren't translated.

## Write inclusive documentation

### Gendered language

| Recommended | Not recommended |
| --- | --- |
| Equipment installation takes around 16 person-hours. | ...16 man-hours. |
| Build AI that benefits humanity. | Build AI that benefits mankind. |

Use singular `they`, `their`, `theirs`. Avoid specifying gender unless it is
integral. Avoid examples that assume a gender binary.

### Figurative language

Avoid idiom, metaphor, and figures of speech—they are imprecise, distracting,
and hard to translate. Don't use a term in a metaphorical sense (no "pets
versus cattle" for stateful versus stateless systems). Use industry-standard
terms your audience already understands.

### Ableist language

Avoid `crazy`, `insane`, `blind to`, `blind eye to`, `cripple`, `dumb`.

| Recommended | Not recommended |
| --- | --- |
| Before launch, give everything a final check for completeness and clarity. | ...a final sanity-check. |
| There are some baffling outliers in the data. | There are some crazy outliers. |
| It slows down the service, causing a poor user experience. | It cripples the service... |
| Replace the placeholder in this example. | Replace the dummy variable... |

### Graphic or metaphorical language

Prefer the precise term. Instead of `STONITH`, describe the process of stopping
an errant node. If you must mention such a term, mention it once and
de-emphasize it: "This approach might require you to fence failed nodes
(sometimes referred to as STONITH)."

| Recommended | Not recommended |
| --- | --- |
| If the connection doesn't respond, check for errors. | If the connection hangs, check for errors. |
| Point to **File**, and then click **New**. | Hover over File, and hit New. |

Some industry terms have a specific technical meaning with no accurate
synonym—`terminate` and `execute`, for example. Use the most precise term for
the
context.

### Diverse and inclusive examples

Use diverse names, genders, ages, and locations. Avoid US-specific cultural
references. When writing about older adults, avoid `the elderly`, `the aged`,
`seniors`, `senior citizens`, `80 years young`; use `older adults`, `aging
population`, or state the relevant relative age.

Avoid divisive framings—`native speakers` versus `non-native speakers`, for
example; usually the document doesn't need the distinction at all. Avoid
socially charged technical terms (`blacklist`, `native feature`, `first-class
citizen`) even where they remain common.

### Replacing non-inclusive terms

**Established terms.** Name the term once in parentheses, then use the
replacement throughout:

- "To make sure that administrators get the notification, add them to an
  allowlist (sometimes called a whitelist)."
- "In this model, a Jenkins controller (master) handles HTTP requests."

Often it's better to rewrite than to substitute:

- Recommended: You can allow requests from a range of IP addresses by entering
  a CIDR block.
- Not recommended: You can allowlist a range of IP addresses...

**Code terms.** When the term is a name or keyword you can't change, minimize
it. Never use a non-inclusive name or keyword outside code font.

- "The configuration file helps you create a parent node (which is named
  `master` in the file)."
- "Start the replica by using the `START SLAVE` statement."

Afterwards use the preferred term (`parent node`, `replica`), and refer to the
literal name only in code font.

### Disability and accessibility language

- Don't describe people without disabilities as `normal` or `healthy`. Use
  `nondisabled person`, `sighted person`, `hearing person`, `person without
  disabilities`, `neurotypical person`.
- Research how the community you're writing about prefers to be identified.
  Avoid terms that erase personhood (`the disabled`, `a quadriplegic`); prefer
  `people with disabilities`, `a quadriplegic person`. But many communities
  prefer identity-first language—common in autistic, blind, and Deaf
  communities—and capitalization varies. Research and follow the community.
- Avoid terms projecting judgment: `victim of`, `suffering from`,
  `wheelchair-bound`. Use `experiencing`, `living with`, `uses a wheelchair`.
- Avoid euphemisms: `physically challenged`, `special`, `differently abled`,
  `handi-capable`.

## Jargon

Jargon is specialized, often figurative terminology that stands in for a larger
concept: `camel case`, `swim lane`, `break-glass procedure`, `out-of-the-box`.
It also covers overloaded words like `solution`, `support`, `workload`.

Some jargon is widely understood, and including it can help readers who search
for it. Decide with these questions:

- **Can you write around it?** Instead of "Hold a post-mortem," write "When the
  project is finished, review what processes worked."
- **Is there a more specific term?** `affected area` for `blast radius`,
  `import` or `load` for `ingest`, `ready-made` for `off-the-shelf`.
- **Using it once?** Describe it in plain language and put the jargon in
  parentheses, or link to a trusted definition: "You then move the task to an
  earlier part of the process (also known as shifting left)."
- **Using it throughout?** Define it in parentheses on first reference: "the
  same state as a cold standby (a backup or redundant system that's identical
  to a primary system)."
- **Is it in a command or code sample?** Use the word only in direct reference
  to the code item, in code font: "Add a user to the allowlist (`whitelist`) by
  entering the following: `whitelist adduser EMAIL_ADDRESS`."

## Third-party content

Don't copy content from another source—it might violate copyright.
Paraphrase and link. This covers text, images, code, logos, and speech.

Avoid copying from third-party documentation, websites, books, blogs, videos,
images, and podcasts; from dictionaries, encyclopedias, and Wikipedia; from
open source project documentation (license terms vary widely); and from GitHub
(per-user licensing). When in doubt, don't.

- Recommended: a recovery point objective (RPO), which is the maximum
  acceptable length of time during which data might be lost from your app due
  to a major incident.
- Not recommended: Recovery Point Objective (RPO): "RPO is the maximum targeted
  period in which data (transactions) might be lost..." (quoted from Wikipedia).

## Why the guide doesn't explain itself

The source guide mostly omits rationale, because most rules trace back to the
same four reasons—accessibility, localization, globalization, ease of
understanding—and because many rules are one good option chosen for
consistency. When you need a reason for a rule, it is almost always one of those
four.
