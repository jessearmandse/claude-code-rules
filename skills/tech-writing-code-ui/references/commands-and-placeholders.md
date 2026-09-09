# Command-line syntax and placeholders

## Best practices

- **Link to the command reference** inline, in the text that introduces the
  command or the series of steps: "To connect to the instance, use the
  [`gcloud compute ssh` command]:".
- **Use as few arguments as possible.** Work out which arguments the task
  actually needs in the recommended path, and let the reference carry the rest.
- **Provide a click-to-copy example the reader doesn't have to edit.** Ideally the
  block contains only runnable code and placeholders.

Square brackets, pipes, braces, and ellipses—the notation for optional,
mutually exclusive, and repeatable arguments—break a command if the reader
pastes them. Keep them out of copyable blocks.

## Formatting a command

- HTML: `<pre>`. Markdown: a code fence.
- When a line exceeds 80 characters, break before a single hyphen, double hyphen,
  underscore, or quotation mark. Indent continuation lines by four spaces so they
  align.
- Every line except the last must end with the continuation character, or the
  command won't run:
  - Linux and Cloud Shell: a space then a backslash (` \`)
  - Windows: a space then a caret (` ^`)
- Format placeholder text as a placeholder, and follow the command with a
  descriptive list of the placeholders.
- End punctuation on option and argument descriptions: full sentences get periods;
  single words and noun phrases don't, unless the list mixes both. Same rule as
  list punctuation.
- For `bash` and `sh`, follow the quotation mark style in Google's shell style
  guide.

## Command prompt

For a block with multiple lines of input, start each input line with the prompt
symbol. If you don't want the prompt copied, turn off text selection for it—with
CSS, for example.

Never show the current directory before the prompt, even when the instruction
changes directories. But when the context of the interface changes—local
machine to remote machine—add a new prompt indicator for the new context.

```
$ adb shell
shell@ $ screencap /sdcard/screen.png
shell@ $ exit
$ adb pull /sdcard/screen.png
```

The prompt (`$`) is optional for a one-line command. If a document contains both
multi-line and one-line commands, use the prompt for all of them.

Use **separate code blocks for input and output**:

```
$ cat ~/.ssh/my-ssh-key.pub
```

The output is similar to the following:

```
ssh-rsa KEY_VALUE USERNAME
```

## Optional arguments

Square brackets, one pair per optional item. Here `GROUP` is required and the
other two are optional:

```
gcloud dns GROUP [GLOBAL_FLAG] [FILENAME]
```

## Mutually exclusive arguments

Curly braces, choices separated by a pipe. The reader picks exactly one:

```
{FILE_1|FILE_2}
```

Nesting is allowed. In the following, the left side requires both flags, and the
right side requires `--bucket` with an optional `--source`:

```
{--source=CLOUD_SOURCE --source-url=SOURCE_URL | --bucket=BUCKET [--source=LOCAL_SOURCE]}
```

## Repeatable arguments

Three dots, no spaces:

```
gcloud dns GROUP [GLOBAL_FLAG ...]
```

## Optional arguments in click-to-copy commands

Pick one of these four approaches instead of shipping breakable characters:

**1. Remove the optional arguments.** Use only what the common case needs, and
link to the reference.

> To get an aggregate list of all VM instances in all zones for a project, use
> the `gcloud compute instances list` command:
>
> ```
> gcloud compute instances list
> ```
>
> If you want to narrow the list to a specific zone, use the previous command
> with the `--zones` flag.

**2. Use a separate code block per option.**

> To create a bootable Compute Engine image, use the
> `gcloud compute images import` command:
>
> ```
> gcloud compute images import IMAGE_NAME \
>     --source-file=SOURCE_FILE
> ```
>
> If you're importing an image with an existing license, specify the `--byol`
> flag:
>
> ```
> gcloud compute images import IMAGE_NAME \
>     --source-file=SOURCE_FILE \
>     --byol
> ```

**3. Document the options as separate tasks**, each under its own heading.

**4. Tell the reader the command contains optional arguments.** When you must
include the notation, say so when introducing the command:

> ...use the `gcloud compute instance-groups managed create-instance` command with
> one or multiple `--stateful-disk` flags. In the following example, you
> optionally specify the `auto-delete` subflag to keep or discard each disk when
> the VM is permanently deleted:
>
> ```
> gcloud compute instance-groups managed create-instance NAME \
>     --instance=VM_NAME \
>     --stateful-disk=device-name=DEVICE_NAME,source=DISK[,auto-delete=DELETE_RULE]
> ```

Follow it with a concrete example that has no notation.

## Output from commands

Don't show output for every command. Include it only when it adds value—the
reader needs to copy a value from it, or verify one.

Introduce it with one of:

- The output is similar to the following:
- The output is the following:

Customize when you need to point at something specific: "The output is similar to
the following, in which the `IP` column shows the IP address for each resource:".

Mark omitted output lines with `...` on its own line—three periods, never the
ellipsis character:

```
Reading file status
Upload done, resetting board...
...
Wakeup reason: 0
```

Note that omitted **code** in a sample uses a language-appropriate comment
instead.

## Command-line terminology

- Don't map `gcloud` CLI nomenclature onto Linux command nomenclature.
- Linux commands are complicated. Describe what the whole command does rather
  than naming each element.
- Ask whether the reader actually needs the name of a command-line element, or
  whether explaining the command is enough.

### gcloud commands

```
gcloud GROUP | COMMAND [--account=ACCOUNT] [--configuration=CONFIGURATION] \
    [--flatten=[KEY,...]][--format=FORMAT] [--help] [--project=PROJECT_ID] \
    [--quiet, -q][--verbosity=VERBOSITY; default="warning"] [--version, -v]
```

The `gcloud` syntax distinguishes a **command** from a **command group**, but in
documentation, command-line contents are generally called commands. A **flag** is
any element other than the command or group name. A command or flag can take an
**argument**, such as a region value.

In the following command:

```
gcloud ml-engine jobs submit training ${JOB_NAME} \
    --package-path=trainer \
    --module-name=trainer.task \
    -- \
    --data_dir=gs://${BUCKET}/data
```

- `ml-engine` is a command group; `jobs` is an `ml-engine` command group;
  `submit` is a `jobs` command group; `training` is a `submit` command.
- `${JOB_NAME}` is an argument referring to an environment variable set earlier.
- `--package-path` is a flag set to a path.
- `--` in isolation separates the `gcloud` arguments from the user arguments that
  follow.

`option` works as a catchall term when you don't want to drag the reader into
specialized nomenclature.

### Linux commands

Linux command syntax is notoriously complex; this covers only the common
elements.

```
find /usr/src/linux -follow -type f -name '*.[ch]' | xargs grep -iHn pcnet
```

- `find` is the command name.
- `/usr/src/linux` is an argument specifying a path—easier to just call it a
  path.
- `-follow` is an option. The hyphen, often called a dash here, is part of the
  option.
- `-type` is an option with the value `f`.
- `-name` is an option with the value `'*.[ch]'`, where `*` is a metacharacter
  signifying a wildcard. Metacharacters are used for globbing (filename
  expansion) and also include `?` and `^`.
- The pipe (`|`) redirects the results to `xargs grep -iHn pcnet`. Other
  redirection symbols include `>`, `<`, `<<`, and `>>`. Redirection captures
  output from one thing and sends it as input to another.

### Linux signals

These terms are discouraged elsewhere in documentation, but are correct in the
context of process control.

| Signal | Description |
| --- | --- |
| `SIGKILL` | Kills a specified process, all members of a process group, or all processes. Can't be caught, blocked, or ignored. Don't substitute cancel, end, exit, quit, stop, or terminate. |
| `SIGTERM` | Requests that a process terminate, giving it a chance to clean up child processes. Don't substitute cancel, end, exit, quit, or stop. |
| `SIGQUIT` | Sent from a keyboard to quit a process. Some processes can catch, block, or ignore it. Don't substitute cancel, end, exit, quit, or stop. |
| `SIGINT` | Interrupts a process immediately; the default action terminates it gracefully. Can be handled, ignored, or caught—sent when a user presses Control+C, for example. Don't substitute suspend, end, exit, pause, or terminate. |
| `SIGPAUSE` | Tells a process to pause until a signal arrives that terminates it or invokes a signal-catching function. Don't substitute cancel or interrupt. |
| `SIGSUSPEND` | Temporarily suspends execution, used to prevent delivery of a signal during a critical section. Don't substitute pause or exit. |
| `SIGSTOP` | Stops execution for later continuation on `SIGCONT`. Can't be caught, blocked, or ignored. Don't substitute cancel, end, exit, interrupt, quit, or terminate. |

## Placeholders

A placeholder represents a value the reader must replace, or—in example output—a
value that varies. Give it a descriptive name: `PROJECT_ID` represents a
project ID; `HTTP_RESPONSE_CODE` in output represents a response code the reader
isn't expected to set.

- In general don't use a bare `x` or a run of `x`s. Where a run of `x`s is the
  standard, as in HTTP status codes, it's fine.

### Formatting

**Inline, representing code or a command:**

- HTML: `<code><var>PLACEHOLDER_NAME</var></code>`
- Markdown: `` *`PLACEHOLDER_NAME`* ``—an asterisk before the opening backtick
  and after the closing one

**Inline, not representing code:** HTML `<var>PLACEHOLDER_NAME</var>`.

**In a code block:**

- HTML: `<pre>` with `<var>` around each placeholder:

  ```html
  <pre>
  gcloud compute forwarding-rules create <var>FORWARDING_RULE_NAME</var> \
      --global | --region=<var>REGION</var> \
      --network=<var>NETWORK</var>
  </pre>
  ```

- Markdown: a code fence, with plain uppercase text—you can't apply formatting
  inside a fence.

Keep brackets, braces, and ellipses **outside** the `var` element.

### Placeholder text

Uppercase with underscore delimiters: `API_NAME`, `METHOD_NAME`. Not `API-name`,
`API_name`, `API name`, `api_name`, `api-name`, or `apiName`.

If uppercase-with-underscores is a bad fit for the context, use something else
that makes sense—and be internally consistent.

No possessive adjectives: not `MY_API_NAME`, not `YOUR_API_NAME`.

### Explaining placeholders

Explain a placeholder the first time you use it. Repeat the explanation only when
it helps: a long document, a long procedure with several placeholders, or a
document nobody reads start to finish.

**One placeholder:**

> Stream the build logs to the Google Cloud console:
>
> ```
> gcloud builds log --stream=BUILD_ID
> ```
>
> Replace `BUILD_ID` with the ID of the `WORKING` build that you copied in the
> preceding step.

**Two or more:** follow the command with a list, introduced by "Replace the
following:", in the order the placeholders appear. Explain each one even when the
value seems obvious. Each item is `` `PLACEHOLDER`: description `` with the
description starting lowercase. Introduce an example inside a description with an
em dash or `such as`.

> ```
> bq mk \
>     --project_id=ADMIN_PROJECT_ID \
>     --location=LOCATION \
>     --target_job_concurrency=CONCURRENCY \
>     --reservation \
>     RESERVATION_NAME
> ```
>
> Replace the following:
>
> - `ADMIN_PROJECT_ID`: the project that owns the reservation
> - `LOCATION`: the location of the reservation
> - `CONCURRENCY`: the maximum concurrency target
> - `RESERVATION_NAME`: the name of the reservation

### Placeholders in output

Same pattern, with a different introduction: "This output includes the following
values:". Use `var` elements to mark the placeholders in the output, list them in
the order they appear, and describe each one starting lowercase.

## Code samples

- Follow the indentation rules of the language's own style guide—usually two
  spaces, sometimes four, occasionally tabs. This is about code samples, not
  commands.
- Wrap at 80 characters for markup and scripting languages. Verbose languages
  (Swift, Java, Kotlin, C#) run longer—don't split a signature or declaration to
  hit the limit. See the house override in the skill's Code samples section. Wrap
  earlier than 80 if readers are likely to have narrow windows or to print the
  page.
- Mark code blocks as preformatted: `<pre>` in HTML; in Markdown, indent every
  line by four spaces or use a fence.
- Indicate omitted code with a comment in the sample's language—never three dots
  or the ellipsis character. A block containing an omission shouldn't be
  click-to-copy.

  ```yaml
  apiVersion: serving.knative.dev/v1
  kind: Service
  # Several lines of code are omitted here.
  spec:
    template:
      spec:
        containers:
        - image: IMAGE_URL
  ```

- Precede a sample with an introductory sentence or paragraph. Colon if the
  sample follows immediately; period if there's material in between, or if the
  introduction's last sentence isn't about the sample.

  - Recommended: The following code sample shows how to use the `get` method. For
    information about other methods, see [link]. *[sample]*
  - Recommended: The following code sample shows how to use the `get` method:
    *[sample]* For information about other methods, see [link].
  - Not recommended: The following code sample shows how to use the `get` method.
    For information about other methods, see [link]: *[sample]*

Google's public code style guides on GitHub cover C++, HTML/CSS, Java,
JavaScript, and Python. Some open source projects override them—Java in AOSP
follows the AOSP Java Code Style for Contributors.
