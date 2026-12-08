# Imperial Fists Archive

The wiki of the Imperial Fists. Built with MkDocs Material and published free on GitHub Pages.

## First-time setup (about 15 minutes, done once, on a computer)

1. **Create a GitHub account** at github.com.
2. **Create the repository:** click **+** (top right), then **New repository**. Name it `imperial-fists-wiki`, choose **Public**, and click **Create repository**.
3. **Upload the files:** click **uploading an existing file**, drag in everything from inside the unzipped folder (including `.github`), and click **Commit changes**. On a Mac, press **Cmd + Shift + .** in Finder to show the hidden `.github` folder. A red X in the Actions tab at this point is expected.
4. **Turn on the website:** **Settings**, then **Pages**, then set **Source** to **GitHub Actions**.
5. **Publish:** **Actions** tab, then **Publish wiki**, then **Run workflow**. Wait for the green tick. The wiki is live at `https://YOURUSERNAME.github.io/imperial-fists-wiki/`.

You don't need to edit any files. Your username and any custom domain are filled in automatically every time the site publishes.

### If the .github folder didn't upload

In the repository, click **Add file**, then **Create new file**. Type the name `.github/workflows/publish.yml` (the slashes create the folders), paste in the contents of that file from the zip, and commit.

## Your own domain (optional)

1. Buy a domain from a registrar such as Porkbun, Namecheap or Cloudflare.
2. In the repository, go to **Settings**, then **Pages**, then **Custom domain**. Type the domain and click **Save**. Do this before step 3.
3. At the registrar's DNS settings, delete any existing records for `@` and `www`, then add four **A** records for `@` pointing to `185.199.108.153`, `185.199.109.153`, `185.199.110.153` and `185.199.111.153`, and one **CNAME** record for `www` pointing to `YOURUSERNAME.github.io`. (On Cloudflare, set each record to **DNS only**, grey cloud.)
4. Wait (up to 24 hours), then tick **Enforce HTTPS** under **Settings**, then **Pages**.
5. Run the **Publish wiki** workflow once more.

## Turn on the phone image editor (5 minutes, once)

This lets you add uniform screenshots and other pictures from your phone, without GitHub.

1. Go to **app.pagescms.org** and click **Sign in with GitHub**.
2. When asked, **install the Pages CMS GitHub App** and give it access to the `imperial-fists-wiki` repository.
3. Open the `imperial-fists-wiki` project. You'll see **Wiki images**, with a slot for every picture on the site.

From then on, see **Help → How to Edit → Adding images from your phone** on the wiki. To let officers add images, invite them by email under **Collaborators**. They don't need GitHub accounts.

The editor's settings live in `.pages.yml`, and the chosen images are recorded in `wiki-images.yml`. Both are managed for you.

## Letting officers edit

**Settings** → **Collaborators** → **Add people**, then enter their GitHub username. They can then use the pencil icon on any wiki page.

## Writing pages

See the **Help → How to Edit** page on the wiki itself.

## Folder layout

| Path | What it is |
|---|---|
| `docs/` | Every wiki page, one `.md` file each |
| `docs/images/` | Pictures used on pages |
| `docs/stylesheets/wiki.css` | The Wikipedia-style look. No need to touch |
| `mkdocs.yml` | Site name, settings and the menu order |
| `.github/workflows/publish.yml` | Rebuilds the site after every change. No need to touch |
| `requirements.txt` | Software versions. No need to touch |
| `.pages.yml` | Settings for the phone image editor. No need to touch |
| `wiki-images.yml` | Which uploaded image goes in which slot. Filled in by the editor |
| `docs/images/uploads/` | Photos uploaded from the editor |
| `tools/` | Scripts that place uploaded images. No need to touch |
