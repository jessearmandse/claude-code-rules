# API reference code comments

When documenting an API, provide a complete reference, typically generated from
source code using document comments that describe every public member. Adapt
these guidelines to the language; this doesn't specify markup.

## Documentation basics

Every one of these needs a description:

- Every class, interface, struct, and similar member (C++ union types, for
  example).
- Every constant, field, enum, and typedef.
- Every method, including each parameter, the return value, and any exceptions
  thrown.

Strong recommendations:

- Put a code sample of roughly 5-20 lines at the top of each unique page.
- Put all API names, classes, methods, constants, and parameters in code font, and
  link each name to its reference page. Most generators do this automatically.
- Put string literals in code font and in double quotation marks—`"wrap_content"`,
  `"true"`.
- Match the spelling of a class name to the code exactly, capitals and all, with
  no spaces: `ActionBar`.
- Never pluralize a class name. Add a plural noun: `Intent` objects, `Activity`
  instances—not `Intents`, not `Activities`.
- When a class name is also a common term, you can refer to the concept with the
  ordinary English word, lowercase and not in code font: activities, action bar.

## Classes, interfaces, structs

The first sentence states the intended purpose or function, with information that
can't be deduced from the name and signature. Later sentences explain how to use
the API: how to invoke or instantiate it, key features, best practices, pitfalls.

Many tools extract the first sentence for the class list, so make it unique,
descriptive, and short. Also:

- Don't repeat the class name in the first sentence.
- Don't write "this class will/does ...".
- Don't put a period anywhere before the real end of the sentence—some
  generators terminate the short description at the first period. That's another
  reason to write `for example` instead of `e.g.`.

Android's `ActionBar` opens with:

> A primary toolbar within the activity that may display the activity title,
> application-level navigation affordances, and other interactive items.

## Members

Keep constant and field descriptions as brief as possible, and link to the
methods that use them.

`ActionBar.DISPLAY_SHOW_HOME`:

> Show 'home' elements in this action bar, leaving more space for other
> navigation elements. This includes logo and icon.
>
> See also: `setDisplayOptions(int)`, `setDisplayOptions(int, int)`

## Methods

The first sentence states what action the method performs. Later sentences explain
why and how to use it, any prerequisites, the exceptions that can occur, and
related APIs. Document dependencies—Android permissions, for example—needed to
call the method, and what happens when one is missing ("the method throws a
`SecurityException`", "the method returns `null`").

`Activity.isChangingConfigurations`:

> Checks whether this activity is in the process of being destroyed in order to be
> recreated with a new configuration. This is often used in `onStop` to determine
> whether the state needs to be cleaned up or if it's passed on to the next
> instance of the activity using `onRetainNonConfigurationInstance`.

Use **present tense** throughout: "Adds a new bird to the ornithology list."
"Returns a bird."

### Description openings

| Method kind | Start with |
| --- | --- |
| Performs an operation and returns data | The verb for the operation: "Adds a new bird to the ornithology list and returns the ID of the new entry." |
| Getter returning a boolean | "Checks whether ..." |
| Getter returning anything else | "Gets the ..." |
| Turns on an ability or setting | "Sets the ..." |
| Updates a property | "Updates the ..." |
| Deletes something | "Deletes the ..." |
| Registers a callback or element | "Registers ..." |
| Callback (usually named `on...`) | "Called by ..."—for example, "Called by Android when ...". Later: "Subclasses implement this method to ..." |
| Convenience method constructing the class object | "Creates a ..." |

### Parameters

- Capitalize the first word; end with a period.
- Start a non-boolean parameter description with "The" or "A" where possible: "The
  ID of the bird you want to get." "A description of the bird."
- A boolean parameter that tells the API to do something: state what happens for
  each value. "`enableCertificateValidation`: If true, validates the SSL
  certificate before proceeding. If false, trusts the certificate without
  validating it."
- A boolean parameter that declares an already-established state: "True if ...;
  false otherwise."—"True if the zoom is set; false otherwise."
- In this context, don't put `true` and `false` in code font or quotation marks.
- For a parameter with default behavior, describe the behavior for each value or
  range, then state the default using the format `Default:`.

### Return values

Be brief; put detail in the class description.

- Non-boolean: start with "The ..."—"The bird specified by the given ID."
- Boolean: "True if ...; false otherwise."—"True if the bird is in the
  sanctuary; false otherwise."

### Exceptions

- If the generator inserts the word "Throws", begin with "If ...": "If no key is
  assigned."
- Otherwise begin with "Thrown when ...": "Thrown when no key is assigned."

### Deprecations

Tell the reader what to use instead, and—if you version the API—which version
first deprecated it. Only the first sentence appears in the summary and index, so
put the replacement there; later sentences can explain why.

- Deprecated. Use `#CameraPose` instead.
- Deprecated. Access this field using the `getField` method.

## Verbs in reference documents

Phrase the main method description in terms of what the method does, not what the
developer uses it to do—which mostly shows up as a trailing `-s`.

- Recommended: `tasks.insert`: Creates a new task on the specified task list.
- Not recommended: `tasks.insert`: Create a new task on the specified task list.
