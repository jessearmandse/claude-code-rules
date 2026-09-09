# Procedures

A procedure is a sequence of numbered steps for accomplishing a task. For lists
that aren't procedures, see the Lists section of the skill.

## Introductory sentences

Introduce a procedure with a sentence that adds context the heading doesn't
already give. If the heading says what the procedure is and no more context is
needed, skip the introduction.

Colon if the procedure follows immediately; period if other material (such as a
note) comes between. An imperative introduction is fine. A fragment completed by
the steps is not.

- Recommended: To customize the buttons, follow these steps:
- Recommended: Customize the buttons:
- Recommended: To customize the buttons, do the following:
- Not recommended: To customize the buttons:

## Single-step procedures

One sentence, formatted as a bulleted list item.

Recommended:

- To clear (flush) the entire log, click **Clear logcat**.

Not recommended: "To clear (flush) the entire log, follow this step:" followed by
a one-item list.

## Sub-steps

Sub-steps take lowercase letters; sub-sub-steps take lowercase Roman numerals. A
step that has sub-steps behaves like a list introduction: end it with a colon or
a period.

Recommended:

1. To add a VM instance, do the following:
   1. Click **Create instance**.
   1. For **Name**, enter a name for the VM instance, and then do the following:
      1. For **Region**, specify where you want to deploy the VM instance.
      1. For **Machine type**, select an option.
   1. Click **Create**.
1. To connect to the VM instance by using SSH, click **SSH**.

## Order of components within a step

1. Describe the action to take.
2. Give the command, if needed.
3. Explain any placeholders in the command.
4. Explain the command in more detail, if needed.
5. Show the command's output, if needed.
6. In a separate paragraph, explain the result of the action or the output, if
   needed.

Example:

> 1. Plan the Terraform deployment:
>
>        terraform plan -out=NAME
>
>    Replace `NAME` with the name of your Terraform plan.
>
>    The `terraform plan` command does the following:
>
>    - Parses the Terraform configuration, building a list of resources to
>      provision.
>    - Refreshes the current state of resources already provisioned.
>    - Creates a plan to make provisioned resources match the parsed
>      configuration.
>
>    The output is similar to the following:
>
>        Plan: 26 to add, 0 to change, 0 to destroy.
>        ------------------------------------------------------------
>        This plan was saved to: NAME
>
>    The output shows what resources to add, change, or destroy.

## Multi-action steps

One step per action, except that sequential menu selections can be combined with
angle brackets:

- Click **Next > Finish**.
- Click **File > New > Document**.

If a step feels too long, split it.

## Multiple procedures for the same task

If there's more than one way to complete a task, document one procedure that
works for all readers. When you must document several, separate them into
different pages, headings, or tabs.

Choose the procedure that:

- can be completed with a keyboard alone,
- is shortest, and
- uses a programming language most of your audience knows.

## Repetitive procedures

Don't repeat a procedure. Reference it and link to it: "Create a user as you did
in the previous step."

## Optional steps

`Optional:` as the first word, followed by a colon.

- Recommended: Optional: Type an arbitrary string ...
- Not recommended: (Optional) Type an arbitrary string ...

## Steps that say where

State the location—the tool, console, or field—before the action.

Recommended:

- In Google Docs, click **File > New > Document**.
- In the Google Cloud console, go to the **Monitoring** page.

Not recommended:

- Click **File > New > Document** in Google Docs.
- Go to the **Monitoring** page in the Google Cloud console.

If a set of procedures is split across headings, restate the location in the
first step of each procedure, even when it hasn't changed.

## Steps with goals

State the goal before the action.

- Recommended: To start a new document, click **File > New > Document**.
- Not recommended: Click **File > New > Document** to start a new document.

The "To ..." form can imply the step is optional. When that risk is real, use the
colon form instead:

- Recommended: Start a new document: click **File > New > Document**.

Decide by asking how the step's goal relates to the procedure's goal. In a
procedure for creating a bar chart, "To create the chart" is obviously required
and "To enhance the chart" won't confuse anyone—but "To sort the data by date"
might read as optional, so write "Sort the data by date:" instead.

## Steps with results or justifications

State the action first, then the result, in the same paragraph. Watch out for
repetitiveness and for over-bolding UI elements.

Recommended:

- Click **Run**. The query results appear after the query runs.

Recommended:

1. Click **Enter**.
1. In the **New file** dialog that appears, click **Next**.

Not recommended:

1. Click **Enter**. The **New file** dialog appears.
1. In the **New file** dialog, click **Next**.

Some steps benefit from a justification, also stated after the action: "Store the
private key in a secure location. You need it later."

## Summary of guidelines

| Guidance | Recommended | Not recommended |
| --- | --- | --- |
| The first sentence of a step includes an imperative verb. | Clone the repository that contains the sample data. | You need the project ID later in this document. Retrieve the project ID. |
| Use complete sentences. | | |
| Use parallel structure and consistent verb form. | Download the service account key to your local machine. Click **More**, and then click **Download**. | Download the service account key to your local machine by clicking **More** and then clicking **Download file**. |
| `Optional:` as the first word of an optional step. | Optional: Type an arbitrary string... | (Optional) Type an arbitrary string... |
| Set the context—tool or environment—and restate it in each procedure under a new heading. | In Cloud Shell, connect to the development cluster. / In the Google Cloud console, go to the **BigQuery** page. | |
| Write in the order the reader follows. Location before action. | In Google Docs, click **File > New > Document**. | Click **File > New > Document** in Google Docs. |
| Purpose before action. | To start a new document, click **File > New > Document**. | Click **File > New > Document** to start a new document. |
| No directional language. If an element is hard to find, provide a screenshot. | Click **Menu**. / In the preceding diagram,... | Click the button with three lines. / In the diagram below, ... |
| No `please`. | To open a document, click **File > Open**. | To open a document, please click **File > Open**. |
| Avoid "run the following command"; say what the command does. | In Cloud Shell, deploy the load generator:... | In Cloud Shell, deploy the load generator by running the following command:... |
| If the reader must press Enter, include it in the step. | Click the search box, type `custom function`, and then press **Enter**. | Two separate steps. |
| Don't include keyboard shortcuts. | Copy the command, and then paste it... | Press Ctrl+C, and then press Ctrl+V... |
| When there's more than one way, give only the best way. | | |
| Give the reader what they need to prepare in advance. This supports task management, executive functioning, memory, and emotional regulation. | The following hardware and software are required:... | |
| As few steps as possible; limit interruptions. | | |
| One reader decision at a time; one instruction per list item. | | |

For code samples and commands inside procedures, see `tech-writing-code-ui`.
