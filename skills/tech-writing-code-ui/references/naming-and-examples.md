# Names, naming, and example data

## Product names

**Capitalization.** Google product names are title case—every word capitalized
except prepositions like `of` and `on` and articles like `a` and `the`. Use title
case except when matching a UI label.

For any product, follow the official capitalization used by the brand, company,
software, service, feature, or open source community that defines the term.

- In a Kubernetes context, follow the Kubernetes docs: "A Job creates one or more
  Pods."
- Outside that context, ordinary words stay lowercase: "The Cloud Scheduler job
  publishes a message to a Pub/Sub topic."
- If an official name starts lowercase, keep it lowercase even at the start of a
  sentence—but it's better to rewrite: "You can use macOS to run the app," not
  "macOS can run the app."

**Feature names.** A feature is a distinctive attribute or capability of a
product, usually described by what it does. Feature names are generally lowercase
unless officially capitalized. When unsure, follow the precedent in other
documents about that feature, and match a UI label when you're referring to one.

**Don't shorten.** Use the full trademarked name. Don't abbreviate except to match
a UI label, and then make clear you mean the product and not something else with a
similar name. Also consider whether you need the product name throughout—once
you've established that you're discussing Anthos Service Mesh, you can frame most
of the document around the concept of a service mesh.

**Articles.** Don't put `the` before a product name unless the name modifies
something else. Do use `the` before tool and API names.

- Recommended: Using Cloud Datastore with Cloud Dataproc
- Recommended: The Cloud Datastore options page
- Recommended: The Google Cloud console / The Transcoder API / The `gcloud` CLI
- Not recommended: Using the Cloud Datastore with Cloud Dataproc

Pick the indefinite article by the sound of the product name in context: "An
Anthos Service Mesh environment", "A Service Mesh environment".

**`service`.** It's fine to call Google products services—"the Google Kubernetes
Engine service". If `services` becomes ambiguous, use the product names.

**Never use a product or feature name as a verb.**

**Possessives and plurals.** Don't form a possessive from a feature name, product
name, or trademark when describing function or performance, regardless of who owns
it. Use the name as a modifier or rephrase with `of`. Don't pluralize them either.
See `tech-writing-grammar`.

- Recommended: monitor Google Search performance / the performance of Google
  Search
- Not recommended: monitor Google Search's performance

A company name takes `'s` ("Google's new office is nearby") but not when it's
functioning as a trademark.

## Trademarks

Follow any usage guidelines the trademark owner provides. For Google marks, see
"About our trademarks and how to use them."

Use a trademarked term **only as a modifier of a noun**—never as a noun by
itself, never as a verb. Never form a possessive or plural from a trademark, and
never alter it.

- Recommended: Another option is to use a Chromebook notebook computer.
- Not recommended: Another option is to use a Chromebook.
- Not recommended: Chromebook's features rely on an internet connection.
- Not recommended: For information about Chromebook computers, google "notebook
  computers".

## Filenames

**Naming:**

- Lowercase. Most Unix-style systems are case sensitive, so
  `Impersonate-Service-Accounts.html` and `impersonate-service-accounts.html` are
  two different files.
- Hyphens, not underscores, to separate words: `query-data.html`. Search engines
  read hyphens as word breaks; underscores generally aren't recognized, which
  hurts SEO.
- Standard ASCII alphanumerics only.
- No generic names like `document1.html`.

Exceptions: if a directory already uses underscores throughout and changing it
isn't feasible, stay consistent—adding `lesson_4.jd` next to `lesson_1.jd` is
fine. Tools that generate reference documentation may impose their own naming; let
them.

- Recommended: `avoiding-cliches.jd`
- Sometimes OK: `avoiding_cliches.jd`
- Not recommended: `avoidingcliches.jd`, `avoidingCliches.jd`,
  `avoiding-clichés.jd`

**Referring to a file:**

- Code font.
- The word `file` after the filename: "the `build.sh` file".
- The exact spelling, even when it violates the naming guidelines.
- If a sample of the file appears on the page, introduce it with a sentence that
  includes the filename: "In the following `build.sh` file, modify the default
  values for all parameters:".

**File interactions.** Never use a file type as a verb.

- Recommended: Extract a zip file.
- Not recommended: Unzip a zip file.

**File types.** Use the formal type name, not the extension. Type names are often
all caps because many are acronyms.

- Recommended: a PNG file, a Bash file
- Not recommended: a `.png` file, an `.sh` file

| Extension | File type name | Extension | File type name |
| --- | --- | --- | --- |
| `.adoc` | AsciiDoc file | `.pdf` | PDF file |
| `.csv` | CSV file | `.png` | PNG file |
| `.exe` | executable file | `.ps` | PowerShell file |
| `.gif` | GIF file | `.py` | Python file |
| `.img` | disk image file | `.sh` | Bash file |
| `.ipynb` | IPYNB file | `.sql` | SQL file |
| `.jar` | JAR file | `.svg` | SVG file |
| `.jpg`, `.jpeg` | JPEG file | `.tar` | tar file |
| `.json` | JSON file | `.tf` | Terraform file |
| `.md` | Markdown file | `.tiff` | TIFF file |
| `.txt` | text file | `.wasm` | Wasm file |
| `.yaml` | YAML file | `.zip` | zip file |

## Example domains and names

Never use real domain names, email addresses, or people's names in examples, and
never reveal PII—domain names, email addresses, phone numbers, people's names,
project names, credit card numbers. Use fictitious examples or placeholders such
as `USER_ID` or `EMAIL_ADDRESS`.

### Domain names

IANA reserves these for documentation: `example.com`, `example.org`,
`example.net`.

Google owns these specifically for documentation use: `altostrat.com`,
`examplepetstore.com`, `example-pet-store.com`, `myownpersonaldomain.com`,
`my-own-personal-domain.com`, `cymbalgroup.com`.

For an internationalized domain name, use one of the IDN Test TLDs: "Hostnames
that include non-ASCII characters are encoded using Punycode. For example,
`http://مثال.إختبار` is encoded as `xn--kgbechtv`."

### Email addresses

Combine an example domain with an example person name: `dana@example.com`. Generic
addresses like `support@example.net` are fine. Don't use person names, product
names, or made-up names in email addresses.

### Person names

Draw given names from this list: Alex, Amal, Ariel, Bola, Charlie, Cruz, Dana,
Dani, Hao, Ira, Izumi, Jie, Kai, Kalani, Kim, Kiran, Lee, Lucian, Luka, Mahan,
Noam, Nur, Quinn, Raha, Rosario, Sasha, Tal, Taylor, Tristan, Yuri.

For a surname, use an initial after the given name: `Quinn N.`, `Dana A.`

Fictitious people are read by real people. Include a variety of jobs, cultural
contexts, and backgrounds. Use `they`/`their`/`theirs` and avoid specifying gender
unless it's integral—and avoid examples that depend on a gender binary. If you
must specify gender, note that some names on the list imply a gender in a given
language or culture, so check for a conflicting connotation.

Watch for stereotypes: don't disproportionately assign gendered personas to
executive roles, or particular ethnic personas to developer and engineer roles.

Don't use the Alice and Bob cast unless you're documenting a technical
specification that uses those characters—and then use only names from that cast.

### Company names

Use `Example Organization`. To distinguish two fictional companies, add a
description: `Enterprise Example Organization`, `Startup Example Organization`.

### Phone numbers

Use a US number in the reserved range `800-555-0100` through `800-555-0199`.
Never a real phone number. Format with non-breaking hyphens (`&#8209;`); see
`tech-writing-structure` for the full formatting rules.

### IP addresses

IPv4, from the RFC 5737 documentation ranges:

- `192.0.2.0`—`192.0.2.255`
- `198.51.100.0`—`198.51.100.255`
- `203.0.113.0`—`203.0.113.255`

Ranges: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`.

IPv6, from the RFC 3849 range: `2001:db8::`,
`2001:db8:ffff:ffff:ffff:ffff:ffff:ffff`, `2001:db8:1:1:1:1:1:1`. Range:
`2001:db8::/32`.

### Street addresses

Never a real street address. Use one of:

- 1800 Amphibious Blvd., Mountain View, CA 94045
- Avenida da Pastelaria, 1903, Lisbon, 1229-076
- 8 Rue du Nom Fictif, 341 Paris

### Project names

Create a meaningful, descriptive name that applies to the reader's environment.
Never `foo`, `bar`, or `baz`. Where you need several, append a numbering scheme:
`staging`, `frontend-development`, `backend-development`, `production-1`,
`production-2`.

### Service account IDs

Use the numeric ID `123456789012345678901`.
