# Figures and other images

Use an image only when it provides a useful visual explanation of something
that's hard to express in words. For screenshots, be discreet: capture only the
UI that matters to the discussion.

## Creating and saving images

- Any drawing tool for diagrams; any capture tool for screenshots.
- **Never** an image of text, code, or terminal output. Use real text.
- Diagrams: SVG when possible—it stays sharp when zoomed. Otherwise PNG,
  unless there's a good reason for another format. Never a transparent
  background.
- Animation and video: not animated GIF. Use a more efficient format such as
  MP4.
- Be consistent within a document set: the same operating system for all
  screenshots, and the same treatment of window chrome and drop shadows.
- Crop to the relevant information. A single button doesn't need the whole
  window, and cropping future-proofs the screenshot against unrelated UI changes.
- **Never include PII.** Cover it with a solid-color overlay at 100%
  opacity—blurs and mosaics can be reversed. When exporting to a layered format
  such as
  PDF or TIFF, flatten the image.
- Never use image maps: they're bad for accessibility, browser support varies,
  they misbehave on mobile when scaled, and maintaining a coordinate overlay is
  expensive. Provide a list of text references after the image instead.
- Use descriptive filenames. See `tech-writing-code-ui` for filename rules.

## Text associated with images

Four distinct things, often confused:

| Element | Purpose |
| --- | --- |
| Introductory sentence | Precedes the image in the body text. Complete sentence. Colon if the image follows immediately, period if other material comes between. Screenshots that immediately follow the procedural text describing the UI don't need one. |
| Alt text | Replaces the image when it can't be seen. |
| Figure caption | Concise summary below the image. Optional. |
| Figure description | Body text conveying the same information the figure conveys. |

### Example

> The following diagram shows how you can apply bounded contexts to an existing
> ecommerce application:
>
> ![Bounded contexts are applied to an application.](...)
>
> **Figure 1.** Application capabilities are separated into bounded contexts that
> migrate to services.
>
> In figure 1, the ecommerce application's capabilities are separated into bounded
> contexts and migrated to services as follows:
>
> - Order management and fulfillment capabilities are bound into the following
>   categories:
>   - The order management capability migrates to the order service.
>   - The logistics delivery management capability migrates to the delivery
>     service.
>   - The inventory capability migrates to the inventory service.
> - Accounting capabilities are bound into a single category:
>   - The consumer, sellers, and third-party capabilities are bound together and
>     migrate to the account service.

HTML:

```html
<p>The following diagram shows how you can apply bounded contexts to an existing ecommerce application:</p>
<figure id="bounded">
  <img src="/images/bounded-contexts.svg"
       alt="Bounded contexts are applied to an application.">
  <figcaption><b>Figure 1.</b> Application capabilities are separated into bounded
  contexts that migrate to services.</figcaption>
</figure>
```

### Alt text

Alt text is a concise description that stands in for the image for screen reader
users, text-only browsers, and low-bandwidth connections. It should account for
the image's **context**, not only its content. `alt` attributes support screen
reader navigability, markup validation, and search.

Use empty alt text (`alt=""`) when the image is decorative or duplicates
information already in the text—a screenshot showing which fields to fill in, a
UI icon, or an image included for visual appeal. The HTML specification's rule:
replacing every image with its alt text should not change the meaning of the
page.

The `alt` attribute is **required** on every `img`, even when its value is empty.
Omitting it entirely can make a screen reader read the filename aloud.

- No `Image of` or `Photo of`.
- Include punctuation—screen readers pause at it.
- Use consistent alt text for repeated instances of the same image.
- Avoid all-caps; some screen readers read capitals letter by letter.
- Introduce diagrams in the body text, not in the alt text.
- Never use a figure caption in place of alt text.
- Write a full sentence or a noun phrase: `alt="Architecture of an app that's
  built with Apps Script."`, `alt="A card message."`
- 155 characters or fewer. If the image carries more than that, summarize in
  `alt` and put the full description in the body text.

### Figure captions

Captions and figure numbers are both optional. With `figcaption`, wrap both the
`figcaption` and the `img` in a `figure` element so they're associated.

- Numbered form: `<b>Figure 1.</b> Description`
- Complete sentences, always with end punctuation.
- Never refer to a figure spatially ("the image above"). Refer to it by number:
  "... as shown in figure 1." Lowercase `figure` except at the start of a
  sentence.
- If you can't use figure numbers, repeat the figure where it's discussed again.
- Don't fold the caption text into the sentence that references the figure.

Not recommended as a caption: `Bounded contexts`—it summarizes nothing.

### Figure descriptions

A figure description explains in text what the figure shows. Any new information
must appear in the text, not only in the image. Use one when the caption can't
carry the figure's full purpose. Punctuate normally.

### Text inside figures

Avoid embedding explanatory text in a graphic: it hurts accessibility and search,
and it raises localization cost. If you must, provide the same information in
text as well.

- Keep embedded text brief; avoid complete sentences and punctuation.
- Never embed the caption or the description in the image.
- Don't invent abbreviations to save space.
- Sentence case, following the heading capitalization rules.
- Numbered callouts are for anchoring a figure description, not for detailed
  annotation.
- Use full trademarked product names.

## High-resolution images

Provide a high-resolution variant with `srcset` alongside `src`. `1x` is
standard resolution, `2x` is double, and so on. Browsers that support `srcset`
pick from it and ignore `src`; browsers that don't fall back to `src`, so `src`
is always required.

```html
<img src="/assets/images/skateboard.png"
     srcset="/assets/images/skateboard.png 1x,
             /assets/images/skateboard_2x.png 2x"
     width="375" alt="" />
```

- `width` matches the CSS pixel size used for the page. Don't set `height`—it's
  calculated from the width and the image's proportions.
- Point `src` at the `1x` image, never the `2x` one. Readers on low-resolution
  screens shouldn't download more than they can display.
- The `2x` filename can be anything—the `2x` descriptor is what matters—but
  `BASENAME_2x.EXTENSION` makes it obvious to humans.
- The `2x` image must be exactly twice the width and height of the `1x` image,
  give or take a pixel.
- Never upscale a `1x` image to make a `2x`. If you only have `1x`, ship it
  alone. If you have a high-resolution original, scale down to both sizes.
- List every available resolution in `srcset`. `3x` and `4x` are supported if you
  have them.
- If you revise an image frequently, using the `2x` file for both `src` and
  `srcset` is an acceptable shortcut until the image stabilizes.

## Layout

- Never position an image manually—no `style` attribute, no margin hacks. Use
  the site's standard CSS image styles.
- Don't make images too small; full column width is fine.
- Consider how the image prints.
- Don't exceed the width of the column the image sits in. If the main column is
  856px, images are at most 856px, and the `2x` variants at most 1712px. Ask
  designers for 856px/1712px pairs.
- Resize full-resolution screenshots; they usually take too much space.
- Don't link to a figure from within the same page, unless the page is long and
  the reference is far away.
- Don't center the image, and don't put an `img` inside a `p`.

## Accessibility resources

- Web Content Accessibility Guidelines (WCAG)
- WCAG general text alternative guidelines
- Using `alt` attributes for `img` elements
- Providing a long description in text near the non-text content
