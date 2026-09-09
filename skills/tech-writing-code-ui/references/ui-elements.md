# UI elements and interaction

## Focus on the task

When practical, state what the reader should accomplish rather than which widget
to poke. That helps the reader understand the purpose and future-proofs the
procedure against UI changes.

- Recommended: Refresh the page.
- Recommended: Expand the **Advanced options** section.

But know your audience. When the point of the procedure is to walk the reader
through the page, or when the UI isn't obvious, name the elements and the
gestures:

- Recommended: Click **Refresh**.
- Recommended: To expand the **Advanced options** section, click the expander
  arrow.

## Terminology

Use the name of the UI element when it adds clarity. Both of these are valid:

- Go to **File > Tools**.
- In the **File** menu, click **Tools**.

Never use slang: not `hamburger icon`, not `zippy`, not `expando`.

### Windows, pages, dialogs, panes, sections

**Window**—most often the entire application window, but also a modular element
you can open and close (Android Studio's **View > Tool Windows**).

- Recommended: In the **MyApp** window, click **Edit**.

**Page**—preferred for a web page, and for a subpage of a console.

- Recommended: In the Google Cloud console, go to the **Deployments** page.
- Not recommended: ...go to the **Deployments** window.

**Dialog**—a smaller window, usually detached, appearing in front of the main
window. Not a "pop-up window".

- Recommended: In the **Welcome** dialog, click **OK**.

**Pane** (or panel)—a distinct rectangular region within a larger window,
usually coupled to surrounding regions, where a window is separate and hideable.
Never call a pane a window, section, area, or column.

- Recommended: In the **Create service account** pane, click **New**.

**Section**—a labeled grouping of options and controls, usually inside a
window, pane, or panel. Never call a section an area or a column.

- Recommended: In the **Create metric** pane, do the following:
  1. In the **Metric type** section, select **Counter**.
  1. In the **Labels** section, click **Add label**.

### Menus and menu bars

The **menu bar** sits at the top of the window or screen and holds **menus**
(**File**, **Edit**), each of which holds related **commands** and nested
submenus.

Refer to an item in a menu as a **command**—not a choice, menu item, or option.
Exception: when documenting how to build an interface, `menu item` is fine.

Refer to a menu as *the LABEL menu*. To point at a command: "In the **File**
menu, select **Open**."

Never use `drop-down` as a synonym for menu.

#### Angle brackets

The alternative to "In the File menu, select Open" is an angle-bracket path:

- Put a non-breaking space (`&nbsp;`) before each angle bracket.
- Wrap the **entire** sequence in one bold element—don't bold each name
  separately.
- Wrap each bracket in a span with `aria-label="and then"`, so screen readers
  don't say "greater than".

HTML:

```html
Select <b>View&nbsp;<span aria-label="and then">></span> Tools&nbsp;<span aria-label="and then">></span> Developer Tools</b>.
```

Markdown:

```markdown
Select **View&nbsp;<span aria-label="and then">></span> Tools <span aria-label="and then">></span> Developer Tools**.
```

This notation is for menu items only. Never use it for a chain of different
element types.

- Recommended: Select **MyApp > Preferences**, and then select the **Languages**
  preference pane.
- Not recommended: Select **MyApp > Preferences > Languages > + > CSS**.

### Navigation menu

A control—usually a pane or window—holding links to pages in an application
or site. Not a navigation bar, navigation pane, navigation panel, or navigation
window.

- Recommended: In the BigQuery navigation menu, click **Scheduled queries**.

### Toolbar

A set of buttons for common actions. A toolbar button that opens a menu is a
**menu button**. Name the toolbar when the reader might need help finding a
button.

- Recommended: On the Google Cloud console toolbar, click **Notifications**.
- Recommended: Click **Notifications**.

### Buttons and icons

A **button** initiates an action when clicked or tapped. Refer to it by its
label.

- Recommended: Click **OK**.
- Not recommended: Click the "OK" button.

An **icon** is a symbol or image representing an object or function; an icon can
also be a button. Write the name as the tooltip reads it, with the icon before
the name. Use a non-breaking space between icon and name if you need one for
readability.

- Recommended: Click **Settings and utilities**. (with the icon)
- Not recommended: Click (icon only). / Click the icon.

If the icon's tooltip matches its name, use an empty `alt` attribute.

To find an icon's name, inspect the element in browser tools and look for
`aria-labelledby`, `aria-label`, `aria-describedby`, `label`, `placeholder`, or
`title`. If a button with an icon has no tooltip, file a bug—tooltips matter
for accessibility and discoverability.

Drop a trailing ellipsis from a label: `Browse ...` is documented as **Browse**.

**No directional language**—not `above`, `below`, `right-hand side`. Options
for hard-to-find elements, in order of preference:

1. Use the icon along with its tooltip name: "Click **Refresh**."
2. Add context: "On the Cloud Run toolbar, click **Refresh**."
3. Add a screenshot.

### Tab

A navigation element shaped like a file tab. Refer to it as *the LABEL tab*.

- Recommended: Select **Tools > Options**, and then click the **Edit** tab.

### Text box

A box the user types in. Use *the LABEL box*, and put what the user types in code
font.

- Recommended: In the **Owner** box, enter your name.
- Recommended: In the **Name** box, enter `wsfc-1`.

In Google Cloud and Google Workspace documentation, use **field** instead of box:
"In the **Instance** field, specify a value less than 64 characters long."

### List box, combo box, spin box

**List box**—offers a list of items. Use *the LABEL list* or *the LABEL box*,
whichever is clearer: "In the **Item** list, select **Desktop**."

**Combo box**—a text box plus a list box. Use *the LABEL box*, and the verbs
type, select, or enter: "In the **Font** box, type or select the font that you
want to use."

**Spin box**—a box whose value is set by clicking arrows or typing. Use *the
LABEL box* and the verb enter: "In the **Font Size** box, enter a font size."

### Checkbox

A small box indicating whether an option is on or off. Use *the LABEL checkbox*.

Avoid the verbs `check` and `uncheck`—they're ambiguous. Use `select` and
`clear`:

- Recommended: Select the **Automatically check for updates** checkbox.
- Recommended: Clear the **Bookmarks** checkbox.

For state, use `selected` and `isn't selected`:

- Recommended: Make sure that the **Bookmarks** checkbox is selected.

### Radio button

A small button for choosing one of a group of mutually exclusive options. Refer
to it by its label, or refer to the group by the group's label.

- Recommended: Select **Do not remember passwords**.
- Recommended: For **Startup mode**, select an option.

### Expander arrow

The element that expands or collapses a section. Avoid referring to it
explicitly; when you must, use **expander arrow** and **expandable
section**—never `expando` or `zippy`.

### Toggle

The element that switches between on and off. Never use `toggle` as a
verb—describe the action.

- Recommended: To turn on the setting, click the **Wi-Fi** toggle.
- Recommended: In **Settings**, click the **Magic mode** toggle to the on
  position.

## Prepositions

| Preposition | Elements | Examples |
| --- | --- | --- |
| `in` | dialogs, fields, lists, menus, panes, windows | In the **Alert** dialog, click **OK**. In the **Name** field, enter `wsfc-1`. In the **Item** list, select **Desktop**. In the **File** menu, click **Tools**. In the **Metrics** pane, click **New**. In the **Task** window, click **Start**. |
| `on` | pages, tabs, toolbars | On the **Create an instance** page, click **Add**. On the **Edit** tab, click **Save**. On the **Dashboard** toolbar, click **Edit**. |

## Verbs for actions on the page

click, choose, drag, enable, enter, type, go to, hold the pointer over, press,
select, tap, turn on, turn off.

See the word list in `tech-writing-grammar` for the exact usage of each.

## Keyboard keys

Use the `kbd` element: `Press <kbd>Control+C</kbd>.` renders as "Press
**Control+C**." With non-HTML markup, use monospace formatting—that's how `kbd`
renders.

- Uppercase letter keys: **Control+S**, never **Control+s**.
- For a key whose value the reader types as text input, use `code`, not `kbd`.
- Refer to a key by its name, or *the KEY key* if that's ambiguous: "Press
  **Esc**." / "Press the **Esc** key."
- Spell out modifier names—Command, Control, Option, Shift. Never symbols.
- Key combinations take the form MODIFIER+KEY: **Control+V**; with Shift,
  MODIFIER+Shift+KEY: **Control+Shift+?**.
- Multiple operating systems: Windows and Linux first, macOS in parentheses—"To
  copy, press **Control+C** (or **Command+C** on macOS)." Never "Press
  Ctrl+C (⌘+C)."
- Spell out confusable characters in a shortcut: comma, hyphen, period, plus.
- Call it a **keyboard shortcut** or a **key combination**.
- `press` for causing an action; `enter` or `type` for entering text.

Note that procedures themselves shouldn't rely on keyboard shortcuts—see
`tech-writing-structure`.
