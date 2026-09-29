# Command-line syntax and placeholders

## Best practices

- **Link to the command reference** inline, in the text that introduces the
  command or the series of steps: "To connect to the instance, use the
  [`aws ssm start-session` command]:".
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
  - Linux, macOS, and AWS CloudShell: a space then a backslash (` \`)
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

Square brackets, one pair per optional item. Here `INSTANCE_ID` is required and
the other two are optional:

```
aws ec2 describe-instance-status --instance-ids INSTANCE_ID \
    [--include-all-instances] [--region REGION]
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
aws ec2 describe-instances [--instance-ids INSTANCE_ID ...]
```

## Optional arguments in click-to-copy commands

Pick one of these four approaches instead of shipping breakable characters:

**1. Remove the optional arguments.** Use only what the common case needs, and
link to the reference.

> To list all EC2 instances in the default Region for your profile, use the
> `aws ec2 describe-instances` command:
>
> ```
> aws ec2 describe-instances
> ```
>
> If you want to narrow the list to a specific Availability Zone, use the
> previous command with the `--filters` option.

**2. Use a separate code block per option.**

> To launch an EC2 instance, use the `aws ec2 run-instances` command:
>
> ```
> aws ec2 run-instances \
>     --image-id AMI_ID \
>     --instance-type INSTANCE_TYPE
> ```
>
> If you want to connect to the instance over SSH with an existing key pair,
> specify the `--key-name` option:
>
> ```
> aws ec2 run-instances \
>     --image-id AMI_ID \
>     --instance-type INSTANCE_TYPE \
>     --key-name KEY_PAIR_NAME
> ```

**3. Document the options as separate tasks**, each under its own heading.

**4. Tell the reader the command contains optional arguments.** When you must
include the notation, say so when introducing the command:

> ...use the `aws autoscaling create-auto-scaling-group` command with the
> `--launch-template` option. In the following example, you optionally specify
> the `Version` key to pin a launch template version instead of using the
> default version:
>
> ```
> aws autoscaling create-auto-scaling-group \
>     --auto-scaling-group-name GROUP_NAME \
>     --launch-template LaunchTemplateId=TEMPLATE_ID[,Version=VERSION] \
>     --min-size MIN_SIZE \
>     --max-size MAX_SIZE \
>     --vpc-zone-identifier SUBNET_IDS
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

- Don't map AWS CLI nomenclature onto Linux command nomenclature.
- Linux commands are complicated. Describe what the whole command does rather
  than naming each element.
- Ask whether the reader actually needs the name of a command-line element, or
  whether explaining the command is enough.

### AWS CLI commands

```
aws [--debug] [--output=FORMAT] [--profile=PROFILE] [--query=QUERY] \
    [--region=REGION] COMMAND SUBCOMMAND [PARAMETERS ...]
```

The AWS CLI syntax distinguishes a **command**—the service, such as `ec2`—from a
**subcommand**—the operation, such as `run-instances`—but in documentation,
command-line contents are generally called commands. An **option** is any element
that starts with `--`; the reference calls a subcommand's options its
**parameters**, and the options that apply to every command **global options**.
An option can take an **argument**, such as a Region code.

In the following command:

```
aws ec2 run-instances \
    --image-id ${AMI_ID} \
    --instance-type t3.micro \
    --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=web}]' \
    --region us-east-1
```

- `ec2` is a command; `run-instances` is an `ec2` subcommand.
- `${AMI_ID}` is an argument referring to an environment variable set earlier.
- `--instance-type` is an option set to an instance type.
- `--tag-specifications` takes a value in shorthand syntax. The quotation marks
  stop the shell from expanding the brackets and braces.
- `--region` is a global option; it works with any subcommand.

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
value that varies. Give it a descriptive name: `ACCOUNT_ID` represents an
AWS account ID; `HTTP_RESPONSE_CODE` in output represents a response code the reader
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
  aws elbv2 create-listener \
      --load-balancer-arn <var>LOAD_BALANCER_ARN</var> \
      --protocol HTTP [--port <var>PORT</var>] \
      --default-actions Type=forward,TargetGroupArn=<var>TARGET_GROUP_ARN</var>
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

> Stream the build logs to your terminal:
>
> ```
> aws logs tail /aws/codebuild/PROJECT_NAME --follow
> ```
>
> Replace `PROJECT_NAME` with the name of the CodeBuild project that you created
> in the preceding step.

**Two or more:** follow the command with a list, introduced by "Replace the
following:", in the order the placeholders appear. Explain each one even when the
value seems obvious. Each item is `` `PLACEHOLDER`: description `` with the
description starting lowercase. Introduce an example inside a description with an
em dash or `such as`.

> ```
> aws s3api create-bucket \
>     --bucket BUCKET_NAME \
>     --region REGION \
>     --create-bucket-configuration LocationConstraint=REGION \
>     --profile PROFILE_NAME
> ```
>
> Replace the following:
>
> - `BUCKET_NAME`: a globally unique name for the bucket
> - `REGION`: the Region to create the bucket in, such as `eu-west-1`
> - `PROFILE_NAME`: the named profile with permission to create buckets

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
