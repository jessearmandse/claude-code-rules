# Code in text

In ordinary sentences, use code font for most things that have to do with code.
Code font tells the reader that text is meant to be entered verbatim, shows where
the text to enter starts and ends, and separates the entity from surrounding
prose.

`<code>` in HTML; backticks in Markdown. Blocks use `<pre>` or a code fence.

Generally don't put quotation marks around code unless the marks are part of the
code.

## Items to put in code font

Not exhaustive.

| Item | Example |
| --- | --- |
| Attribute names and values | The `imageURL` attribute contains the path for the image file—for example, `https://www.example.com/images/product.jpg`. You can launch an instance using the `c5.4xlarge` instance type in the `us-east-1a` Availability Zone. |
| Class names | The `SnapshotDiskOperator` class includes the `generate_snapshot_name` method. |
| Command output | The output is similar to the following: `Found sysprep-specialize-script-ps1 in metadata.` |
| Command-line utility names | You can use the `kubectl` tool to define a network policy. |
| Data types | Nested data is represented as a `STRUCT` type. |
| Database elements (rows, columns) | The query extracts the `month` and `dayofweek` values from the `datetime` column. |
| Defined (constant) values | The constant `city` has the value `"San Francisco"`. |
| DNS record types | Create a DNS `AAAA` record in your public DNS zone. |
| Element names (HTML and XML) | The `script` and `df-messenger` elements should be in the `body` element. Don't put angle brackets around an element name. |
| Enum names | Generated from the protobuf enum `BOOL = 1;`. |
| Environment variable names | Set the `CHROME_REMOTE_DESKTOP_DEFAULT_DESKTOP_SIZES` environment variable. |
| Filenames, extensions, and paths | Open the `pg_hba.conf` file, typically in the `/etc/postgresql/13/main` directory. |
| Folders and directories | ...in the `deployments` folder of the guide repository. |
| HTTP content-type values | The `Content-Type` header must be set to `application/fhir+json`. |
| HTTP status codes | The HTTP `500 Internal Server Error` status code indicates... |
| HTTP verbs | You can use a `POST` request. |
| IAM role names | Assume the `OrganizationAccountAccessRole` role in the member account. |
| IP addresses | The other nodes should contact this host on IP address `10.10.10.10`. |
| Language keywords | ...after the `FROM` keyword in the format `PROJECT_NAME.DATASET.TABLE_NAME`. |
| Method and function names | The `ST_GEOPOINT` function uses longitude and latitude. To fetch the status, call the `get_job_status` method. |
| Namespace aliases | Apply the package only to the `default` namespace. |
| Package names | The Beautiful Soup library is distributed as the `beautifulsoup4` package. |
| Placeholder variables | Replace `SUBNETWORK_NAME` with the resource ID of the private subnet. |
| Port numbers | Each member Pod must have a container listening on TCP port `50000`. |
| Query parameter names and values | Use the `recursive=true` query parameter with your request. |
| Strings used in commands and code | A condition can specify a page such as `https://hr.example.com`. The `logID` field includes the domain `corpaudits.example.com`. |
| Text input | In the **Key name** field, enter `config-management`. |
| UI elements rendered from entered text | From the **Server name** list, select **`my-sql-cluster1`**. |

## Items to put in ordinary font

If you're referring to any of these as computer input or output, or as a code
entity such as an attribute value, use code font instead.

| Item | Example |
| --- | --- |
| Domain names | The test environment is designed only for standard offerings from example.com. |
| Names of products, services, and organizations | Example Organization has employees who use Google products such as Google Docs. |
| URLs the reader opens in a browser | You can find support at https://support.example.com. It's usually better to format a URL as a link with descriptive link text. |

## Items that are sometimes in code font

**Boolean values.** Code font for the literal data type value (`true`, `false`,
`1`, `0`); plain text when referring to the evaluation of a condition.

- If the update succeeds, returns `true`.
- `enableCertificateValidation`: If true, validates the SSL certificate before
  proceeding. If false, trusts the certificate without validating it.

**Command-line utility names.** When the command shares a name with its project
or product, differing only in capitalization, use code font for the command and
ordinary font for the project.

- Invoke the GCC 8.3 compiler using `gcc` for C programs or `g++` for C++
  programs.
- To send the file over FTP with IPv6, use `ftp -6`.
- The options for the `curl` command are explained on the curl project website.
- The `apt` program includes commands from the `apt-get` and `apt-cache` programs
  for working with APT packages.

**Email addresses.** Code font when the address is computer input or output;
ordinary font, hyperlinked, when it's a way to contact someone.

- Enter the username, not the full email address. For example, enter `alex`, not
  `alex@example.com`.
- For help, contact support@example.com.

## Code in UI elements

If a UI element meets the requirements for code font, use both code font and
bold.

- In the **Network** list, select **`my-net-2`**.
- In the **Query results** pane, the **`Store`** column is displayed.

## Grammatical treatment of code elements

Don't use code elements as if they were English verbs or nouns, and don't inflect
them—no plurals, no possessives. Add a noun after the code element and inflect
that noun instead.

| Recommended | Not recommended |
| --- | --- |
| The `ADDRESS` constant's value is defined in the `settings.h` file. | `ADDRESS`'s value is defined in `settings.h`. |
| To add the data, send a `POST` request. | `POST` the data. |
| To retrieve the data, send a `GET` request. | Retrieve information by `GET`ting the data. |
| You can't close the file before opening it. / You can't call the `close` method for a file before you call `open`. | `Close`ing the file requires you to have `open`ed it first. |
| Takes an array of extended ASCII code points (an array of `INT64` values) and returns `BYTES` values. For `STRING` arguments, returns the original string with all alphabetic characters in uppercase. | Takes an array of extended ASCII code points (ARRAY of INT64) and returns BYTES. |

## Method names

Omit the class name unless including it prevents ambiguity.

- Recommended: To retrieve the zebra's metadata, call its `get` method.
- Not recommended: To retrieve the zebra's metadata, call its `animal.get`
  method.

## HTTP status codes

Single code, with number and name in code font, called a *status code*—never a
response code or an error code. `HTTP` can be dropped when it's clear from
context.

> an HTTP `400 Bad Request` status code

Ranges use `Nxx`, with the number in code font even without the name:

> an HTTP `2xx` or `400` status code

Or an explicit range, also in code font:

> an HTTP status code in the `200`-`299` range

## Linking API terms (Android convention)

In code comments destined for generated reference docs, link the first instance
of each API element—classes, methods, constants, XML attributes—using code
font and a plain `a` element. Later uses in the same section keep code font but
drop the link.

Link `AndroidManifest.xml` elements and attributes to the API guide pages. Link a
widget or layout attribute to its Javadoc in that widget's reference entry.

```html
<a href="/guide/topics/manifest/data-element.html">data</a>
<a href="/reference/android/widget/TextView">TextView</a>
<a href="/reference/android/app/Activity.html#onCreate(android.os.Bundle)">onCreate(Bundle)</a>
<a href="/reference/android/widget/TextView.html#attr_android:inputType">inputType</a>
```

- To link to a method, use the method name as a fragment identifier. Include the
  class name in the link text for a static method. Show the full signature when
  you need to distinguish overloads.
- Link an attribute with the fragment `#attr_android:ATTRIBUTE_NAME`.

Very common classes such as `Activity` and `Intent` don't need linking every
time. When one of these is used as a concept rather than a class, use lowercase
and no code font: activity, service, fragment, view, loader, action bar, intent,
content provider, broadcast receiver, app widget.

When you mean an actual instance, use the formal class name and link it:

- The `Activity` class is an important part of an application's lifecycle...
- The user interface for an activity is provided by a hierarchy of views—objects
  derived from the `View` class.
