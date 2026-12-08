# How to Edit

From the Imperial Fists Archive
{ .tagline }

The Archive is written in **Markdown**, a plain-text format. You do not need to know how to code. Every change you save is published to the site automatically within about two minutes.

## Editing a page from your phone or computer

The easiest way is the **Archive editor** (Pages CMS), which works in any browser:

1. Open **[app.pagescms.org](https://app.pagescms.org)** and sign in. On a phone, use **Add to Home Screen** so it opens like an app.
2. Open the **imperial-fists-wiki** project, then **Wiki pages**.
3. Open the folder and page you want, for example **divisions**, then **reclusiam.md**.
4. Change the text in the **Page text** box and tap **Save**.

The site rebuilds itself. Refresh after about two minutes to see your change. Leave the **Page title** and **Hidden page parts** boxes alone; only the Main Page uses them.

Officers can be invited by email under **Collaborators** in the editor, with no GitHub account needed.

### Editing on GitHub instead

The **pencil icon** at the top right of every article opens the page on GitHub. That works too, for anyone with a GitHub account and edit access: make your change and click **Commit changes**.

## Formatting

| You type | You get |
|---|---|
| `**bold**` | **bold** |
| `*italic*` | *italic* |
| `## Heading` | A section heading (appears in the Contents box) |
| `### Smaller heading` | A sub-heading |
| `- item` | A bullet point |
| `1. item` | A numbered list |

Leave an empty line between paragraphs.

## Links to other articles

Link to any article by its file name, wherever it is in the Archive:

<pre class="example"><code>&#91;Reclusiam](reclusiam.md)</code></pre>

The text in square brackets is what readers see. The part in round brackets is the file name of the article. To link to a section of an article, add `#` and the section name in lowercase, with dashes for spaces:

<pre class="example"><code>&#91;Prelatarius](reclusiam.md#prelatarius)</code></pre>

Section front pages are all called `index.md`, so link to those with the folder name: <code>&#91;Companies](../companies/index.md)</code>.

## Images

1. Go to the `docs/images` folder on GitHub.
2. Click **Add file**, then **Upload files**, and upload your image. Use a short file name with no spaces, such as `first-company-banner.png`.
3. In the article, add:

<pre class="example"><code>!&#91;Description of the image](first-company-banner.png)</code></pre>

### Image with a caption, on the right

<pre class="example"><code>&lt;figure class="thumb" markdown&gt;
!&#91;First Company banner](first-company-banner.png)
&lt;figcaption&gt;The banner of the First Company.&lt;/figcaption&gt;
&lt;/figure&gt;</code></pre>

Add `left` after `thumb` to put it on the left: `class="thumb left"`.

## Adding images from your phone { #uniform-screenshots }

Every picture slot on the wiki (uniforms, helmets, insignia, portraits) can be filled from a phone, without opening GitHub. Each empty slot shows a grey placeholder that tells you where to find it in the image editor, for example **Reclusiam uniforms > Chaplain**.

1. Open **[app.pagescms.org](https://app.pagescms.org)** in your phone's browser and sign in. Tip: use **Add to Home Screen** so it opens like an app.
2. Open the **imperial-fists-wiki** project, then **Wiki images**.
3. Expand the section you want, such as **Reclusiam uniforms**.
4. Tap the slot, such as **Chaplain**, and upload a photo or screenshot from your camera roll. You don't need to rename it.
5. Tap **Save**.

The picture appears on the wiki within about two minutes. To change a picture, upload a new one to the same slot. To go back to the placeholder, clear the slot and save.

Photos are rotated and resized automatically. JPG, PNG, WebP and iPhone HEIC photos all work. Tall, cropped screenshots of the full armor look best.

### Letting officers add images

In the image editor, open the project and go to **Collaborators**, then **Invite collaborator**, and enter their email address. They don't need a GitHub account. They can add and change images, but can't change the editor's settings or invite anyone else.

### Images that aren't in a slot

For a one-off picture in an article, see [Images](#images) above.

## Infoboxes

The box at the top right of an article is an **infobox**. Copy one from [Page Templates](templates.md), or from another article, and change the values. Each row looks like this:

```
| **Rank** | Chapter Master |
```

Keep the empty `| | |` and `|---|---|` lines at the top of the table. They are needed but are not shown.

## References

Put a footnote marker in the text, then the note at the bottom of the page. Notes are collected automatically under a **References** heading at the end of the article:

```
The Chapter was founded in January 2026.[^1]

[^1]: Server records.
```

## Creating a new article

1. In GitHub, open the folder the article belongs in, for example `docs/companies`.
2. Click **Add file**, then **Create new file**.
3. Name it in lowercase with dashes, ending in `.md`, for example `first-company.md`. File names must be unique across the whole Archive.
4. Paste a template from [Page Templates](templates.md) and fill it in.
5. Commit the file.
6. Open `mkdocs.yml` (in the main folder), find the `nav:` section, and add a line for the article under its section, lined up with the others:

```
      - First Company: companies/first-company.md
```

If you skip step 6, the article still exists and can be linked to, but it will not appear in the menus.

## If something goes wrong

If the site does not update, open the **Actions** tab on GitHub. A red mark means the last change broke the build. Click it to see the error, or undo your last change. Every past version of every page is kept, so nothing is ever lost.

<div class="catlinks">Categories: Help</div>
