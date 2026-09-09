# Word list (curated)

A curated subset of the Google developer documentation style guide word list
(598 entries in the original; 271 flagged terms plus 41 high-traffic entries here).
Full list: https://developers.google.com/style/word-list

Two levels of guidance appear in the source:

- **Use with caution** - avoid when possible, or define the term on first use.
- **Don't use** - prefer the replacement in all cases. If the term appears in
  code or is an established keyword, refer to it once in code font and use the
  replacement afterward. See `tech-writing` for how to write around
  non-inclusive code terms.

If a term isn't here, check Merriam-Webster (the guide's preferred dictionary)
and use the first spelling listed.

## High-traffic entries

These come up in almost every document, so they are quoted in full.

**can**

Use can in the following ways:
  - To convey permission or ability (for example, "You can access the server").
  - To refer to an optional action (for example, "You can also view logs with the Log Viewer").
  - To describe a possible outcome (for example, "The process can take 30 minutes"). See also could, may, might, must, should, and would. For information about clarifying who's performing an action, see Active voice.

**could**

Avoid using. Instead, use can where possible. See also can, may, might, must, should and would. For information about clarifying who's performing an action, see Active voice. For information about tenses, see Present tense.

**may**

In general, reserve for official policy or legal considerations. To convey possibility, use can or might instead. To convey permission, use can instead. See also can, could, might, must, should, and would. For information about clarifying who's performing an action, see Active voice.

**might**

Use to convey possibility or an uncertain outcome (for example, "You might be prompted to enter your credentials"). See also can, could, may, must, should, and would. For information about clarifying who's performing an action, see Active voice.

**must**

Use to describe a required action or state (for example, "You must have the Editor role"). You can also write you need in order to convey a requirement. See also can, could, may, might, should, and would. For information about clarifying who's performing an action, see Active voice.

**should, should be**

Generally avoid. Because should is ambiguous by definition, it can be problematic. For more information and alternatives, see Word choice for recommendations and requirements. See also can, could, may, might, must, and would.

**would**

Avoid using. Instead, use can where possible. See also can, could, may, might, must, and should. For information about clarifying who's performing an action, see Active voice. For information about tenses, see Present tense.

**e.g.**

Don't use. Instead, use phrases like for example or such as. Many people confuse e.g. and i.e.

**i.e.**

Don't use. Instead, use phrases like that is. Many people confuse e.g. and i.e.

**etc.**

Avoid using etc., and so forth, and and so on wherever possible. If you really need to use one, use etc. Always include the period, even if a comma follows immediately after. Recommended: Your app might experience problems such as instability or high latency. Recommended: Your app might experience problems, including instability or high latency. Not recommended: Your app might experience instability, high latency, and so on. Not recommended: Your app might experience instability, high latency, etc. Not recommended: If your app experiences instability, high latency, etc., follow these steps:

**following**

It's not necessary to use a noun after following unless it helps provide clarity and enables accessibility. See Tables. Recommended: ... in the following code sample ... Recommended: ... in the following table ... Recommended: ... do the following: ...

**see**

OK as a general term and when referring to links and cross-references. Our research indicates that language relating to sight is OK for a wide range of readers. For more information, see Cross-references and linking.

**once**

If you mean after, then use after instead of once.

**while**

Don't use to indicate a contrast. Instead, use a more precise term, such as although. OK to use to refer to a period of time.

**as**

If you mean because, then use because instead of as. As is ambiguous; it can refer to the passage of time. Because refers to causation or the reason for something.

**since**

If you mean because, then use because instead of since. Since is ambiguous; it can refer to the passage of time. Because refers to causation or the reason for something.

**terminate**

Avoid using as a synonym for stop. Instead, use words like stop, exit, cancel, or end. For a specific context where you can use terminate as a synonym for stop, see Documenting command-line syntax. : In some contexts, such as telephony and networking, terminate has specific technical meanings that aren't synonyms for stop; in those contexts, you can use terminate.

**execute**

Verb commonly used to refer to function calls, SQL queries, and other processes. When the meaning is the same, use the simpler word run instead. If you need to use a more precise term for your context, use that term.

**click**

When the environment is a desktop with a mouse, use click for most targets, such as buttons, links, list items, and radio buttons. Don't use click on. Recommended: Click OK. Not recommended: Click on OK. Hyphenate right-click, left-click, and double-click. When a click or tap action reveals a collapsed list, you can write click to expand or simply expand. It's OK to write click in when referring to a region that needs focus (for example: click in the window), but not when referring to a control or a link. For Android apps, don't use click. Instead, use tap.

**select**

Use to describe choosing an item from among multiple options, selecting text, or marking a checkbox. Recommended: Select Automatically check for updates. Not recommended: Check Automatically check for updates.

**choose**

Choose is fine to use for generic contexts. For UI elements, use select.

**enter**

Use enter to refer to the user entering text. If it's important to not press Enter, explicitly say so. See also type. Recommended: In the Owner box, enter your name. Recommended: In the Size box, type a font size.

**type**

In general, use enter instead of type because there is typically more than one way to enter text than typing (such as pasting text or speaking).

**tap**

In Android documentation, use for on-screen and soft (capacitive) buttons. Use instead of click when the environment is definitely a touch device. Use instead of touch. However, touch & hold (not touch and hold) is OK to use. For mechanical buttons, use press.

**press**

Use when referring to pressing a key or a key combination to cause an action to occur. Also use for mechanical buttons. For on-screen and soft (capacitive) buttons, use tap. Recommended: Press Control+C (or Command+C on macOS).

**enable**

In procedures, use the appropriate label and action for the UI element that the user interacts with. When describing a user action or the state of a UI element, use a more precise term where possible. It's OK to use enable when not referring to a person. For turning on or activating an option or feature, use enable or turn on consistently: - Use the same term in introductory text as described in the procedure. - Use the same term throughout the document unless there's a difference in the UI elements for different procedures. Recommended: To enable the API, click the toggle. Recommended: Enable the API for your project. For making it feasible to do something, use lets you. Recommended: The API lets you detect features in images. Not recommended: The API enables you to detect features in images. Not recommended: The API allows you to detect features in images. In Google Workspace documentation, if possible, use turn on or on instead. If referring to the state of a UI element, use available.

**turn on**

In procedures, use the appropriate label and action for the UI element that the user interacts with. For turning on or activating an option or feature, use turn on or enable consistently. Use the same term consistently throughout your document. Recommended: To turn on Magic Mode, follow these steps. Recommended: In Settings, click the Magic mode toggle to the on position.

**hold the pointer over**

Only use this verb phrase in the following cases: - When the user needs to hold their mouse over a UI element, but not click the UI element. This action involves waiting for the UI to react—for example, waiting for a tooltip to open or waiting for a submenu to open. - When the duration of time is important. The phrase point to is more common. See also point to. Recommended: In the Admin menu, hold the pointer over File, and then click New. Not recommended: In the Admin menu, hover over File, and then click New.

**scroll**

OK to use scroll as a verb, but if possible, instead use a term that isn't specific to implementation. For example, write go to the section, instead of scroll to the section. If you use scroll, don't use directional language like scroll up. For more information, see Accessibility.

**drop-down**

In most cases, you can omit drop-down from phrases like drop-down list or drop-down menu, and just use list or menu. Include drop-down as a modifier only if the omission would cause ambiguity. Don't use drop-down as a standalone noun.

**console**

Don't use in isolation. Instead, use the name of the specific console, such as the Google Cloud console or the Google Admin console. Use the before the name of a console. After giving the full name of a console, you can use a shortened version of the name, such as the Admin console. If you're only discussing the Google Cloud console, after giving the full name you can refer to the console. To refer to a sub-page of a console, use the term page. If a specific term for a browser-based interface is unavailable, use web interface.

**check**

Don't use to refer to marking a checkbox. Instead, use select. Recommended: Select Automatically check for updates. Not recommended: Check Automatically check for updates.

**uncheck**

Don't use to refer to clearing a check mark from a checkbox. Instead, use clear. Recommended: Clear Automatically check for updates. Not recommended: Uncheck Automatically check for updates. Not recommended: Deselect Automatically check for updates.

**native**

Avoid using native to refer to people. When referring to software products, try to use a more precise term—for example, use built-in to describe a feature that's part of a product. The term native isn't necessarily clear—for example, cloud-native could mean that something was written for the cloud, or that it's built in to a cloud platform, or that it currently exists in a cloud platform. Alternatives to a term like cloud-native could include: modern cloud, born in the cloud, cloud first, and cloud-born.

**master**

Use with caution. Never use in conjunction with slave. Where possible, replace master with a specific term that is accurate for the context, such as primary, main, original, parent, initiator, driver, controller, manager, mixer, aggregator, publisher, leader, or active. Guidance | Recommended | Not recommended | Don't use master in conjunction with slave in any context. | Cloud SQL primary/replica | Cloud SQL master/slave | | Avoid using master where possible. | - GKE control plane - Jenkins controller - root key (in security) - primary key (in databases) | - GKE master plane - Jenkins master - master key (in security) - master key (in databases) | If the command or code that you're documenting uses the literal word master, then use this word only in direct reference to the code item (formatted as code), make it clear what you're referring to, and use the new term thereafter. See also slave.

**slave**

Don't use. Instead, use alternative terms appropriate to your domain, such as worker or replica. If you're replacing the terms master and slave together, then consider such combinations as primary/secondary, primary/replica, original/replica, controller/worker, initiator/responder, mixer/leaf, aggregator/collector, publisher/subscriber, leader/follower, and active/standby. If the command or code that you're documenting uses the literal word slave, then use this word only in direct reference to the code item (formatted as code), make it clear what you're referring to, and use the new term thereafter. For example, "Invoke the secondary (`slave`) process directly when debugging issues between the primary and secondary processes." See also master.

**sanity check**

Don't use. Instead, use a term like quick check, confidence check, preliminary check or coherence check.

**abort**

Avoid in general usage. Instead, use words like stop, exit, cancel, or end. In Linux, abort refers to a type of signal that terminates an abnormal process.

**kill**

Avoid when possible. Instead, use words like stop, exit, cancel, or end. For exceptions to this rule, see Documenting command-line syntax.

## Terms to avoid or replace

| Term | Guidance |
| --- | --- |
| & (ampersand) | Don't use & instead of and in headings, text, navigation, or tables of contents. |
| abnormal | Don't use to refer to a person. OK to use to refer to a condition of a computer system. |
| above | Don't use for a range of version numbers. Instead, use later. Don't use to refer to a position in a document. Instead, use earlier or preceding. |
| access (verb) | Avoid when you can. Instead, use friendlier words like see, edit, find, use, or view. |
| account name | Don't use. Instead, use username. |
| actionable | Avoid unless it's the clearest and simplest phrasing for your audience. Instead, leave it out or replace it with a phrase like that you can act on or useful. |
| action bar | In Android documentation, don't use. Instead, use app bar. |
| ad tech | Write out on first mention: advertising technology (ad tech). Don't use adtech or ad-tech. |
| address bar | Use to refer to the URL bar or the combined URL bar and search box in a browser. Don't use omnibox. |
| administrator | In Android documentation, don't use. Instead, use admin. |
| agnostic | Don't use. Instead, use a more precise term like platform-independent. |
| aka | Don't use. Instead, write out also known as, or present an alternative term using parentheses or the word or. You can also write out a definition. |
| allowlist (verb), allowlisted, allowlisting | Don't use as a verb. Instead, rewrite to improve clarity. OK to use allowlist as a noun. |
| allows you to | Don't use. Instead, use lets you. |
| America, American | Use only to refer to the Americas or the American continent. Don't use to refer to the United States. |
| and/or | Don't use unless space is limited, such as in a table. |
| and so on | Avoid using and so on whenever possible. |
| anti-pattern | Avoid using anti-pattern, particularly as a standalone heading. Instead, consider using a more specific and broadly understood term. |
| API | Use API to refer to either a web API or a language-specific API. Don't use API when referring to a method or a class. |
| API Console, APIs console, developer console, dev console, or Google API Console | Don't use. Instead, refer to the Google APIs Explorer or to the Google Cloud console. |
| as of this writing | Avoid because this phrase is implied. The phrase can also prematurely disclose product or feature strategy or inappropriately imply that a product or feature might change ... |
| authN, authZ | Don't use. Instead, use authentication or authorization. |
| autoupdate | Don't use. Instead, use automatically update. |
| -aware | Avoid using as a compound modifier, as in healthcare-aware. OK to use when it's part of a product name, such as Identity-Aware Proxy. |
| bar | Avoid when possible. |
| baz | Avoid when possible. |
| below | Don't use for a range of version numbers. Instead, use earlier. Don't use to refer to a position in a document. Instead, use later or following. |
| best effort | Avoid where possible. Instead, use more specific wording. After providing a description, you can add a phrase like "sometimes referred to as best effort." |
| billing charges | Don't use billing charges to mean charges that appear on a bill. Instead, use billed charges. Use billing charges to describe the cost of creating the bill. |
| black-box | Avoid using black-box, blackbox, or black box to describe monitoring and testing. Consider using a more precise term for clarity. |
| Black Friday | Avoid unless explicitly referring to an event in the US. Instead use peak scale event. |
| blackhat, black hat, black-hat | Don't use. Instead, use precise terms for the kind of violation or practice, such as illegal, unethical, or in violation of rules. |
| blackhole (verb), blackholed (adjective) | Don't use. Instead, use a more descriptive term or phrase, such as dropped without notification. |
| blacklist, black list, black-list | Don't use blacklist, whitelist, and graylist. Instead, use more precise terms that are appropriate for your domain. |
| blacklisted, black listed, black-listed | Don't use. See blacklist. |
| blacklisting, black listing, black-listing | Don't use. See blacklist. |
| blast radius | Don't use. Instead, use a more precise term like affected area or spatial impact. |
| blind | Avoid using blind to or blind eye to. Instead, use more precise terms like ignore, unaware of, disregard, avoid, or reject. Avoid using blind writes. |
| break-glass | Don't use. Instead, use a more precise term depending on context: - To describe a general emergency or procedure that grants emergency access, use emergency access. |
| brown bag, brown-bag | Don't use. Instead, use a more precise term like learning session, lunch and learn, lunchtime learning session, casual training, or informal training. |
| build cop, build sheriff | Don't use. Instead, use a more precise term like build monitor. |
| button | In a UI, a link isn't the same as a button; don't use the term button to refer to a link. |
| canary | Don't use canary as a verb, and don't use canarying. When possible, avoid jargon like canary and canary testing. |
| cell phone, cellphone | Don't use. Instead, use mobile phone, or if you're talking about more than phones, then use mobile device. |
| cellular data | Don't use. Instead, use mobile data. |
| cellular network | Don't use. Instead, use mobile network. |
| chubby | Don't use. Instead, use a word that clearly explains what you mean, such as unused or overextended. |
| CLI | Don't use CLI generically to refer to a command-line interface. Instead, refer to the specific command-line interface, such as the Google Cloud CLI. |
| click here | Don't use. For information and alternatives, see Avoid vague link text. |
| client | In REST and RPC API documentation, client is short for client app—that is, the app that the developer is writing. Don't use client as an abbreviation for client library; |
| Cloud | Don't use as short for Google Cloud. For generic references such as the cloud or hybrid cloud, use lowercase. |
| Cloud console | Don't use. Instead, refer to the full name Google Cloud console. |
| cold | When possible, avoid jargon like cold failover, cold standby, and cold spare. |
| compliant, compliance | Use with caution. A claim that a product or its output is compliant with a standard is a strong statement. |
| comprise | Don't use. Instead, use consist of, contain, or include. |
| config | Avoid when possible. Instead, spell out the full word when it's used in a non-code sense: configuration or configuring. |
| cons | Don't use. Instead, use a more precise term, such as disadvantages. |
| Control+S, Command+S, and other keyboard commands | To refer to a Control character, use Control+CHARACTER. Don't use Ctl-S, Cmd-S, or Cloverleaf-S. In most cases, use an uppercase letter for CHARACTER. |
| Copy and paste | Avoid using. Instead, explain what to enter into a field and not how. |
| crazy, bonkers, mad, lunatic, insane, loony | Don't use. Instead, use complicated, complex, baffling, strange, or unexpected, and only for inanimate objects. |
| Create a new ... | Avoid using unless you need to distinguish the item from another recently created item. Instead, use Create a ... |
| cripple | Don't use. Instead, use more precise language. For example, instead of it crippled the server, write it slowed the server down. |
| curated roles | Don't use. Instead, use predefined roles. |
| currently | Avoid because this word is implied. The word can also prematurely disclose product or feature strategy or inappropriately imply that a product or feature might change. |
| Cyber Monday | Avoid unless explicitly referring to an event in the US. Instead use peak scale event. |
| dash | A dash (`—`) isn't the same character as a hyphen (`-`). The characters are used for different purposes. Therefore, don't use the word dash to refer to a hyphen. |
| dashboard | Don't use to refer to the Google Cloud console. |
| deficient | Don't use to refer to a person. OK to use to refer to a condition of a computer system. |
| deformed | Don't use to refer to a person. OK to use to refer to a condition of a computer system or inanimate object. |
| demilitarized zone (DMZ) | Don't use. Instead, use a more precise term like perimeter network. |
| denigrate | Don't use. Instead, use disparage. |
| denylist (verb), denylisted, denylisting | Don't use as a verb. Instead, rewrite to improve clarity. OK to use denylist as a noun. |
| deprecate | To deprecate an item is to recommend against the item's use, typically as a warning that the item will soon be unavailable or unsupported. |
| deselect | Don't use to refer to clearing a check mark from a checkbox. Instead, use clear. |
| desire, desired | Don't use. Instead, use a word like want or need. |
| Developers Console | Don't use. |
| disable | Don't use disable or disabled to describe something that's broken. When describing a user action or the state of a UI element, use a more precise term where possible. |
| disclosure triangle, disclosure widget | Don't use. Instead, use expander arrow. |
| display (verb) | Don't use as an intransitive verb. Display is a transitive verb; therefore, it requires an object. |
| does not yet | Avoid in timeless documentation because this phrase can become outdated. |
| dojo | Don't use. Instead, use a precise term that is accurate for the context, such as training or workshop. |
| downscope | Consider using a more descriptive term like constrain scope or reduce scope. |
| dumb down | Don't use. Instead, use a word or phrase what's happening, such as simplify or remove technical jargon. |
| dummy variable | Don't use to refer to placeholders. Instead, use placeholder. Also don't use if referring to the concept in statistics known as a dummy variable. |
| earlier | Use for a range of version numbers, not lower. In Android documentation, don't use earlier for a range of version numbers. Instead, use lower. |
| edge availability domain | Don't use edge availability zone, metro availability domain, or metro availability zone. Don't shorten to EAD. |
| element | In HTML and XML, a tag is a component of an element that indicates the start or end of the element. |
| email | Not e-mail, Email, or E-mail. Don't use as a verb. Use a specific verb in front of the word. For example, send email. |
| ephemeral external IP address | Don't use ephemeral IP address or external IP address to refer to ephemeral external IP addresses. |
| eventually | Avoid in timeless documentation because this word can become outdated. |
| expander arrow | The UI element used to expand or collapse a section of navigation or content. If you describe this element, use the terms expander arrow and expandable section |
| exploit | Don't use exploit to mean "use." Only use exploit in the negative sense, such as to describe exploiting a security vulnerability. |
| fat | Don't use. Instead, use a precise modifier that conveys the appropriate meaning. |
| female adapter | Don't use. Instead, use a genderless word like socket. |
| final solution | Don't use. Instead, use solution as a standalone term or, depending on the context, definitive, optimal, best, or last solution. |
| firewalls | Don't use in Compute Engine or networking documentation. Instead, use firewall rules. |
| first class, first-class, first-class citizen | Don't use first class or first-class citizen. Instead, use another term that's appropriate for the context, such as higher-order, anonymous, or nested, or loosely describ ... |
| foo | Avoid when possible even though it's a common term in the developer community. Instead, use a clearer and more meaningful placeholder name. |
| for instance | Don't use the phrase for instance to introduce examples to avoid confusion with the noun instance. Instead, use for example, like, or such as. |
| functionality | Use with caution. With respect to hardware or software, functionality refers to a set of associated functions or capabilities and how they work. |
| future, in the future | Avoid in timeless documentation because this word or phrase can become outdated. See also eventually and soon. |
| GBps | Short for gigabytes per second. By convention, we don't use GB/s. |
| Gbps | Short for gigabits per second. By convention, we don't use Gb/s. |
| gender-neutral he, him, or his (or she or her) | Don't use. Instead, use the singular they (see Jane Austen and other famous authors violate what everyone learned in their English class). |
| generative AI | Spell out generative. Use sentence case. Don't use gen AI or Gen AI. Don't hyphenate generative AI as an adjective unless you must do so for clarity. See also AI. |
| ghetto | Don't use. Instead use more precise terms like clumsy, workaround, or inelegant to refer to code that isn't in a production-ready state. |
| gimp, gimpy | Don't use. Instead, use precise, non-figurative language to refer to a deficiency in a component. |
| Google, Googling | Don't use as a verb or gerund. Instead, use search with Google. |
| Google API Console, Google APIs Console | Don't use. |
| Google Developers Console | Don't use. |
| grandfather clause, grand-father clause, grand father clause | Don't use. See grandfathered. |
| grandfathered | Don't use to refer to something that is allowed to violate a rule because it predates the rule. |
| gray-box, grey-box | Avoid using gray-box, graybox, or gray box to describe testing. |
| grayed-out, greyed-out, gray out, grey out | Don't use. Instead, use unavailable. |
| grayhat, greyhat, gray hat, grey hat | Don't use. Follow the guidance for black hat when referring to someone violating rules or laws. |
| graylist, greylist, gray list, grey list, gray-list, grey-list | Don't use. See blacklist. |
| graylisted, greylisted, gray listed, grey listed, gray-listed, grey-listed | Don't use. See blacklist. |
| graylisting, greylisting, gray listing, grey listing, gray-listing, grey-listing | Don't use. See blacklist. |
| gypsy | Don't use. To refer to the people, use Romani, Roma, or Traveller, as appropriate for the specific group you're referring to. |
| hamburger, hamburger menu | Don't use. Instead use the `aria-label` for that particular icon. For example, menu Menu. |
| hang, hung | Don't use to refer to a computer or system that is not responding. Instead, use stop responding or not responding. |
| he, him, his | Don't use a gendered pronoun except for a specific individual of known gender. Use they and their for the general singular pronoun. |
| health check | Use with caution. When describing an action taken for a computer system, only use the term health check if this is the term that appears in the interface. |
| healthy | Don't use. See health check. |
| higher | Don't use for a range of version numbers. Instead, use later. Don't use to refer to a position in a document. Use earlier or preceding. |
| hit | Don't use as a synonym for click, press, or type. |
| holiday, the holidays | Don't use to refer to the end of the year. Instead, refer to specific quarters or months. |
| hot | When possible, avoid jargon like hot failover, hot standby, and hot spare. |
| hotspot | In databases, hotspots occur when a small number of nearby rows are accessed frequently in a short period of time, causing CPU spikes and affecting performance. |
| housekeeping, house keeping, house-keeping | Don't use. Instead, use less figurative and more precise terms, such as maintenance and cleanup. |
| hover | Don't use. Instead use hold the pointer over. |
| in order to | Avoid in order to; instead, use to. Use in order to when needed to clarify meaning or to make something easier to read. |
| Interconnect connection | Only use Interconnect connection relative to a product as follows: - CDN Interconnect connection - Cloud Interconnect connection - Dedicated Interconnect connection - Par ... |
| interconnect type | Don't use. Instead, use connection type. Examples of connection types are a dedicated connection or a connection provided by a service provider. |
| interface | OK to use as a noun. Don't use as a verb. Instead, use interact, talk, speak, communicate, or other similar terms. |
| jank, janky | Use only to refer to a glitch or problem with graphics that is caused by a loss of data or inadequate refresh rate. Don't use otherwise. |
| just | Avoid. Usually, just is a filler word that you can delete without affecting your meaning. |
| k8s | Don't use. Instead, use Kubernetes. |
| KBps | Short for kilobytes per second. By convention, we don't use KB/s. |
| Kbps | Short for kilobits per second. By convention, we don't use Kb/s. |
| kebab, kabob, kebab menu, kabob menu | Don't use. Instead use the `aria-label` for that particular icon. For example, more_vert More. |
| kebab case, kabob case, kebab-case, kabob-case | Don't use. Instead, use dash-case. |
| key | Don't use as an adjective in the sense of crucial or important. |
| lame | Don't use. Instead, use precise, non-figurative language to refer to a deficiency in a component. |
| later | Use for a range of version numbers, not higher. A release with the highest version number might not be the latest version. |
| latest | Avoid in timeless documentation because this word can become outdated. |
| learnings | Don't use. Instead, refer to knowledge or things that you learned. |
| left-nav, right-nav | Don't use directional language. |
| legacy | If possible, use a more precise term. If you do use legacy, include or point to a definition to clarify what you mean in the current context. |
| let's (as a contraction of let us) | Don't use if at all possible. |
| leverage | Avoid using if you mean use. If possible, use a more precise term. For example, use, build on, or take advantage of. |
| long press | In Android documentation, don't use. Instead, use touch & hold. (Not touch and hold.) |
| lower | Don't use for a range of version numbers. Instead, use earlier. Don't use to refer to a position in a document. Instead, use later or following. |
| male adapter | Don't use. Instead, use a genderless word like plug. |
| man hours, manhours, man-hours | Avoid using gendered terms. Instead use terms like person hours. |
| man-in-the-middle (MITM) | Avoid using gendered terms. Instead use terms like on-path attacker or person-in-the-middle (PITM). |
| manmade, man made | Avoid using gendered terms. Instead use a word like artificial, manufactured, or synthetic. |
| manned | Avoid using gendered terms. Instead use terms like staffed or crewed. |
| manpower, man power, man-power | Avoid using gendered terms. Instead use terms like staff or workforce. |
| MBps | Short for megabytes per second. By convention, we don't use MB/s. |
| Mbps | Short for megabits per second. By convention, we don't use Mb/s. |
| media type | In general, use the term media type. In contexts where you need to refer to a content type—For example, if you mention the `Content-Type` HTTP header—it's okay to use con ... |
| method | In programming contexts where method refers to a member of a class (as in Java), avoid also using the word generically to mean "approach" or "manner." |
| MIME type | MIME stands for "Multipurpose Internet Mail Extensions," and was originally used to refer to email standards. Don't use MIME when you mean media type. |
| mobile | Don't use mobile as a standalone noun. Instead, specify mobile phone, or if you're talking about more than phones, then use mobile device. |
| mom test | Don't use mom test, grandmother test, grandma test, or girlfriend test. Instead, use terms like beginner user test or novice user test. |
| monkey, monkey test | Don't use monkey to refer to people. When referring to tests, refer to the specific function. For example: automated, random tests. |
| navigation bar | Don't use to refer to a navigation menu. |
| network IP address | Don't use. Instead, use internal IP address. |
| new, newer | Avoid in timeless documentation because this word can become outdated. |
| ninja | Don't use to refer to a person. Instead, use a term such as expert. |
| nonce | Use with caution: this term has a secondary slang meaning that can cause confusion for global readers. |
| NoOps | Don't use. Instead, use fully managed. If you must include the term, define it at first use with language such as fully managed or no operations, but not non-operational. ... |
| now | Avoid when describing features of products or services because this word is implied. |
| nuke | Don't use. Instead use remove or attack. For example, a denial-of-service attack. |
| old, older | Don't use to refer to a previous version of a product. Instead, use earlier. Make sure that you provide a version number by which to understand earlier. |
| omnibox | Don't use. Instead, use address bar. |
| on-premises | Not on prem, on premise, or on-premise. Hyphenate when used as any part of speech. Use to refer to a customer's resources that they manage in their own facilities. |
| outpost | Don't use. Instead, use channel. |
| outside the box, out of the box, out-of-the-box | Avoid using in a figurative way. OK to use literally. |
| overview screen | In Android documentation, don't use. Instead, use recents screen. |
| path | Avoid using filepath, file path, pathname, or path name if possible. |
| peer gateway | Don't use on-premises gateway when you mean a peer gateway. A peer gateway can be an on-premises device or service or another cloud gateway. |
| peer network | Don't use on-premises network when you mean a peer network. A peer network can be an on-premises network or another cloud network. |
| per | To express a rate, use per instead of the division slash (/), unless space constraints require the use of the slash. |
| performant | Avoid where possible. Instead, use a more precise term. |
| persist | Don't use as a transitive verb. It's best to avoid using as a verb at all, especially in passive voice. |
| pets versus cattle, pets vs. cattle, pets v. cattle | Don't use. Instead, use more precise terms like persistent versus dynamic or manually configured versus automated. |
| please | Don't use please in the normal course of explaining how to use a product, even if you're explaining a difficult task. Don't use the phrase please note. |
| pop-up, popup | Don't use. To describe a window that appears and asks for, or presents, additional information, use dialog. |
| portal | Don't use to refer to the Google Cloud console. |
| possible | Don't use possible or impossible to mean you can or you can't. |
| postmortem | Avoid in general usage. Instead, use retrospective. In disaster recovery (DR) and DevOps contexts, use blameless postmortem. |
| practitioner | Avoid using without any supporting information to define the roles that you're referring to. |
| preferred pronouns | Don't use. Instead, use pronouns. |
| presently, at present | Avoid because this word or phrase is implied. The word or phrase can also prematurely disclose product or feature strategy or inappropriately imply that a product or feat ... |
| primitive | Use with caution. Don't use primitive in a disparaging sense. |
| pros | Don't use. Instead, use a more precise term, such as advantages. |
| RDP | Don't use as a verb. Instead, use connect using RDP. If it's clear from context that they're using RDP, it's OK to use connect. |
| redline | Don't use as a verb. Instead, use precise terms appropriate to the context. |
| regex | Don't use. Instead, use regular expression. |
| rehost | Use to describe the migration of an app or workload with no changes or minimal changes to that app or workload. Also known as lift and shift. |
| repo | Don't use. Instead, use repository. |
| Representational State Transfer | Don't use. To people unfamiliar with REST, this acronym expansion is meaningless; it's better to refer to it as REST and not explain what it stands for. |
| reservation, off the | Don't use. |
| retarded | Don't use. If you are referring to a system or component being slowed, use the word slowed. |
| retriable, triable | Don't use retriable or triable, unless a code item uses that spelling. Outside of code font, write around the term. |
| review | If you mean "read, potentially for the first time," then use read instead of review. |
| roll out | Don't use to mean a sudden or instantaneous launch. If you use roll out, define what you mean. |
| RTFM | Don't use. Instead, use a more precise phrase like " |
| sane | Don't use. Instead use a word like valid or sensible. |
| scale | Don't use scale alone to say that something is large or increasing. |
| screenshot (noun) | Not screen shot or screensnap. Don't use as a verb; instead, use take a screenshot. |
| sexy | Don't use. Instead, use precise, positive words, such as fast, powerful, or elegant. |
| shall | Avoid shall except under advice from a lawyer. |
| she, her, hers | Don't use a gendered pronoun except for a specific individual of known gender. Use they and their for the general singular pronoun. |
| shift left | In general, avoid using this term to mean moving something earlier in time. Instead, use a less figurative phrase, such as shift earlier or move to an earlier phase. |
| sign into | Don't use. Instead, use sign in to. |
| sign-on, sign on | Don't use either form on its own. Use the hyphenated version as part of single sign-on. |
| single pane of glass | Avoid. This term is used to favorably compare a centralized control and monitoring interface against the alternative of several disparate interfaces. |
| slice and dice | Don't use the phrase slice and dice. Instead, use specific terms appropriate to the task that you're describing. |
| smartphone, smart phone | Don't use. Instead, use mobile phone or phone. If you're talking about more than phones, then use mobile device. |
| soon | Avoid in timeless documentation because this word can become outdated. |
| spin up | As in spin up an instance. Avoid using spin up unless you're referring to a hard disk; instead, use a less colloquial term like create or start. |
| ssh and SSH | Don't use `ssh` or SSH as a verb. SSH is a secure communications protocol; `ssh` is a utility. |
| ssh'ing | Don't use. See also ssh and SSH. |
| static external IP address | Don't use static IP address or external IP address to refer to static external IP addresses. |
| STONITH, STOMITH | Avoid using graphic or metaphorical language. Instead, explain the relevant feature, such as fence failed nodes. |
| surface | Avoid as a transitive verb; instead, use a more specific term, such as make people aware of or expose. |
| tap & hold, tap and hold | In Android documentation, don't use. Instead, use touch & hold. (Not touch and hold.) |
| tarball | Don't use. Instead, use tar file. |
| target | Avoid using as a verb when possible, especially in reference to people. For some readers, target has aggressive connotations. |
| text box, textbox | Don't use. Instead, use box. |
| third party (noun), third-party (adjective) | Spell as third party when used as a noun and as third-party when used as an adjective. Avoid abbreviating to 3rd party or 3rd-party. |
| timeframe | Not time frame. Avoid where possible, or use an alternative such as period, schedule, deadline, or when. But if you do use it, then write it as one word. |
| tl;dr | Don't use. Instead, use something like To summarize, or revise the sentence. |
| touch | In Android documentation, don't use. Instead, use tap. However, touch & hold is OK to use. |
| tribal knowledge, tribal wisdom | Don't use. Instead, use a less figurative term to indicate knowledge held by a group of people. |
| typically | Use to describe what is usual or expected under normal circumstances. |
| UI | Don't use generically to refer to a page or dashboard. Use a more specific term like page or console. If a specific term is unavailable, use web interface. |
| unarchive | Don't use. Instead, use extract. |
| uncompress | Don't use. Instead, use extract. |
| under | Don't use for a range of version numbers. Instead, use earlier. Don't use to refer to a position in the UI. |
| unselect | Don't use. Instead, use clear for checkboxes, and deselect for other UI elements. |
| unsighted | Don't use. See blind. |
| untar | Don't use. Instead, use extract. |
| unzip | Don't use. Instead, use extract. |
| US | OK to use as an abbreviation for United States. Don't use U.S. or U.S.A. |
| utilize, utilization | Use with caution. Don't use utilize when you mean use. It's OK to use utilize or utilization when referring to the quantity of a resource being used. |
| via | Don't use. |
| vice versa | Don't use. Write out the relationship explicitly. To emphasize the reciprocal or contrasting relationship, you can use a more precise term like conversely. |
| VLAN attachment | Don't use the following: interconnect attachment (VLAN), Interconnect attachment, Cloud Interconnect attachment, or any variation thereof. |
| voila | Don't use. |
| voodoo | Don't use. Instead, use a term like mysterious, complicated, or nondeterministic. |
| vs. | Don't use vs. as an abbreviation for versus; instead, use the unabbreviated versus. |
| war room, warroom, war-room | Don't use. Instead, use a more precise term to describe the activity or team. |
| warm | When possible, avoid jargon like warm failover, warm standby, and warm spare. |
| we | Don't use we (or other first-person plural pronouns such as our or us) to address the reader who is performing the tasks that you're documenting. Instead, use you. |
| webmaster, web master | Don't use. Instead, use a more precise term to describe the specific role, such as website owner, website administrator, web content manager, owner of a site. |
| white-box | Avoid using white-box, whitebox, or white box to describe monitoring and testing. Consider using a more precise term for clarity. |
| white glove, white-glove, whiteglove | Avoid using. Instead use terms like high-touch, premium, or platinum-level. |
| whitehat, white hat, white-hat | Don't use. Instead, use precise terms for the kind of compliance, such as legal, ethical, or following the rules. |
| white label, whitelabel, white-label | Don't use. Instead, use a more precise term for your context, such as unbranded, unlabeled, or blank label. |
| whitelist, white list, white-list | Don't use. See blacklist. |
| whitelisted, white listed, white-listed | Don't use. See blacklist. |
| whitelisting, white listing, white-listing | Don't use. See blacklist. |
| will | Avoid. Applies equally to its past tense, would. See also Present tense and Documenting future features. |
| wish | Don't use. Instead, use a word like want or need. |
| with | Don't use with when expressing ownership: Don't use with when expressing use: |
| World Wide Web | Don't use. Instead, use web. |
| ymmv | Don't use. Instead, use something like Your results might vary. |
| zippy | Don't use to refer to expander arrows, unless you're specifically referring to the Zippy widget in Closure. |
