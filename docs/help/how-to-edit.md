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

Officers can be invited by email under **Collaborators** in the editor.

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

For a picture that has a slot (uniforms, helmets, insignia, portraits), use **Wiki images** in the editor: see [Adding images from your phone](#uniform-screenshots).

For a one-off picture inside an article:

1. In the editor, open **Media** and upload the picture. Note the file name it shows after uploading.
2. In the article's **Page text**, add a line like this, using that file name:

<pre class="example"><code>!&#91;Description of the image](/images/uploads/FILE-NAME.jpg)</code></pre>

### Image with a caption, on the right

<pre class="example"><code>&lt;figure class="thumb" markdown&gt;
!&#91;First Company banner](first-company-banner.png)
&lt;figcaption&gt;The banner of the First Company.&lt;/figcaption&gt;
&lt;/figure&gt;</code></pre>

Add `left` after `thumb` to put it on the left: `class="thumb left"`.

## Adding images from your phone { #uniform-screenshots }

Every picture slot on the wiki (uniforms, helmets, insignia, portraits) can be filled from a phone. Each empty slot shows a grey placeholder that tells you where to find it in the image editor, for example **Reclusiam uniforms > Chaplain**.

1. Open **[app.pagescms.org](https://app.pagescms.org)** in your phone's browser and sign in. Tip: use **Add to Home Screen** so it opens like an app.
2. Open the **imperial-fists-wiki** project, then **Wiki images**.
3. Expand the section you want, such as **Reclusiam uniforms**.
4. Tap the slot, such as **Chaplain**, and upload a photo or screenshot from your camera roll. You don't need to rename it.
5. Tap **Save**.

The picture appears on the wiki within about two minutes. To change a picture, upload a new one to the same slot. To go back to the placeholder, clear the slot and save.

Photos are rotated and resized automatically. JPG, PNG, WebP and iPhone HEIC photos all work. Tall, cropped screenshots of the full armor look best.

### Letting officers add images

In the image editor, open the project and go to **Collaborators**, then **Invite collaborator**, and enter their email address. They can add and change images, but can't change the editor's settings or invite anyone else.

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

1. In the editor, open **Wiki pages** and the folder the article belongs in, for example **companies**.
2. Tap **Add** (or **New**) and give it a file name in lowercase with dashes, ending in `.md`, for example `first-company.md`. File names must be unique across the whole Archive.
3. Paste a template from [Page Templates](templates.md) into **Page text**, fill it in, and tap **Save**.

The article exists right away and can be linked to from other pages. To add it to the menus, ask Claude to add it to the site's menu settings.

## If something goes wrong

If a page looks broken after an edit, open it again in the editor and check you didn't change any of the code-like lines (infobox, table borders, image lines). Every past version of every page is kept, so nothing is ever lost: Claude can restore an earlier version of any page.

<div class="catlinks">Categories: Help</div>
