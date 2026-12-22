# md-beauty

**Read and edit your markdown files in a clean, readable style.**

Open a `.md` file, a few files, or a whole folder. You get a sidebar, search, dark mode, colored callouts and a "mark as read" toggle. Your files stay plain GitHub markdown: no front matter and no special syntax.

- **In your browser, nothing to install:** **[open the md-beauty workspace →](https://engmhmoud.github.io/md-beauty/)**. Nothing is uploaded. In Chrome or Edge you can install it as an app.
- **Browser extension (Chrome / Edge):** the same workspace behind a toolbar button, and `.md` files you open in a tab show in this style ([below](#browser-extension-chrome--edge)).
- **For developers:** a command line tool that turns a folder of notes into a website (below).

![md-beauty light mode](docs/screenshot-light.png)

## Command line: your notes as a website

**With Docker (nothing to install):**

```bash
docker build -t md-beauty https://github.com/engmhmoud/md-beauty.git
docker run --rm --user "$(id -u):$(id -g)" -p 127.0.0.1:8000:8000 -v "$PWD":/docs md-beauty serve .
```

`--user` makes pages you add from the browser belong to you, not root.

**With Python 3.10+:**

```bash
pipx install git+https://github.com/engmhmoud/md-beauty.git
md-beauty serve notes/
```

Open http://127.0.0.1:8000. Saving a file reloads the page. If port 8000 is busy, md-beauty uses the next free port and prints it.

## Commands

| Command | What it does |
|---|---|
| `md-beauty serve` | Empty workspace (`./md-beauty-notes`): add or paste your first pages in the browser |
| `md-beauty serve notes/` | Live preview of a folder (all `.md` files inside it); you can add pages too |
| **Folder button** or `o` (while serving) | Switch to another folder without restarting by hand |
| `md-beauty serve intro.md setup.md` | Only these files (and related ones you list) |
| `md-beauty build notes/ -o site` | Static HTML in `site/`, ready for GitHub Pages, Netlify or any web server |
| `--title "My Notes"` | Site name (default: the H1 of `README.md`/`index.md`, or the folder name) |
| `--port 8080` | Use another port (or set `MD_BEAUTY_PORT=8080`) |
| `--host 0.0.0.0` | Open it from other devices on your network |

## Choosing the port

| How | Example | If the port is busy |
|---|---|---|
| Nothing | `md-beauty serve .` | Uses 8000, or the next free port (8001, 8002, …) and prints it |
| `--port` | `md-beauty serve . --port 8080` | Stops and tells you, so you never land on a port you didn't pick |
| Environment variable | `export MD_BEAUTY_PORT=8080` | Same as `--port`; handy as a personal default |
| Docker | `docker run --rm -p 127.0.0.1:8080:8000 -v "$PWD":/docs md-beauty serve .` | Pick the port on the **left** of `-p`; the right side stays 8000 |

With Docker, put the command after the image name: `docker run --rm --user "$(id -u):$(id -g)" -v "$PWD":/docs md-beauty build . -o site` (`--user` keeps the new files owned by you).

## Add pages from the browser

When you serve a folder (or the empty workspace), you can add pages without leaving the browser:

| How | What happens |
|---|---|
| **+** button in the header, or the `a` key | Opens **Add a page**: paste markdown, or upload `.md` files |
| Drop `.md` files anywhere on the page | They are saved and the first one opens |
| `Ctrl+V` anywhere (outside a text box) | Opens **Add a page** with the clipboard text |

Each page is saved as a **real `.md` file** in the folder you serve. Its name comes from the name you type (`guide/my-page` makes a folder too) or from the first `# heading`. md-beauty never overwrites a file: a second `my-page` becomes `my-page-2.md`. The new page opens as soon as it's built.

Adding is off for single files (`serve a.md b.md`), for `build`, and with `--read-only`. It only accepts requests from the page itself. Anyone who can open the page can add files, so keep Docker on `127.0.0.1` as in the examples here, and don't use `--host 0.0.0.0` on networks you don't trust.

## Open another folder

While `md-beauty serve` runs, the **folder** button in the header (or the `o` key) opens **Open folder**:

- Browse your folders (with how many `.md` files each holds), or type or paste a path and press Enter
- **Open this folder** restarts md-beauty on it, on the same port, and the page reloads; nothing is copied
- **Recent** remembers the folders you opened (in this browser)

With Docker, md-beauty only sees what you mount. Mount a parent folder to switch between its subfolders, for example `-v "$HOME/notes":/docs` and then `md-beauty serve project-a`.

## Workspace: read and edit files from your computer, in the browser

The **[live demo's home page](https://engmhmoud.github.io/md-beauty/)** is the workspace. Click **Open folder** or **Open files**, drop `.md` files or a folder anywhere on the page, or paste or type markdown into the box. There's nothing to install, and **nothing is uploaded**: everything stays in your browser.

| | Chrome / Edge | Firefox / Safari |
|---|---|---|
| Open a folder, open files, drop them | Yes | Yes (read once, as a snapshot) |
| Page updates when a file changes | Yes (new and removed files too) | Reload: pick them again |
| Recent folders and files | Yes | No |
| **Edit** and **+ New page** | Save writes back to your files | Save downloads the `.md` file |
| Install as an app | Yes: works offline, and `.md` files get **Open with → md-beauty** | No |

The sidebar shows the folder's files and subfolders, with a filter box. Links between pages, images, callouts, tags and `.md-beauty.yml` (title, order, section names, exclude) all work. When you open single files, links between them work too; the same name twice shows as `notes (2).md`.

**Install as an app (Chrome / Edge).** Click **Install as an app** on the workspace, or the install icon in the address bar. md-beauty then opens in its own window, works offline, and appears in your computer's **Open with** menu for `.md` and `.markdown` files.

**Edge on Linux.** Edge there starts the app without the file you picked in **Open with**. Install the app in Edge's default profile, then, from a copy of this repository, run `./linux/install.sh` (it needs Python 3 and `xdg-utils`). It makes double-clicking a `.md` file open it in the app. Big files (a link over 28 KB, after compression) open in their own window instead, shown by the [browser extension](#browser-extension-chrome--edge) with **Allow access to file URLs** on; without it you see plain text. Files opened in the app this way are copies: **Save as…** asks where to put your edits, and the original doesn't change unless you pick it.

**Text pages.** Paste or type into the box on the home page, or press `Ctrl+V` anywhere outside a text field, and the text becomes a page in a **My text** section of the sidebar. These pages:

- are kept in this browser as you type, so a reload doesn't lose them (they go if you clear the site's data, and browsers limit this storage to a few MB, so use **Save as…** for anything you want to keep long term);
- stay beside whatever you open: files, a folder, or nothing else;
- become real files with **Save as…** (**Download** in Firefox and Safari, where the page also stays in the browser);
- can be removed with **Delete**, and **Recent** on the home page brings them back.

With a folder open, **+ Text** starts an empty text page and **+ New page** creates a file in the folder. With no folder open, **+ New page** makes a text page.

**Editing.** Click **Edit** on a page (or press `e`) to see the markdown on the left and a live preview on the right. **Hide preview** gives the text the full width; **Show preview** brings it back. Save with the button or `Ctrl+S`; **Done** goes back to reading.

- The first save asks the browser for permission to write to the folder (the folder is opened read-only until then).
- Unsaved edits are kept when you switch pages, and a dot marks those pages in the sidebar. Closing the tab warns you.
- Nothing is overwritten silently: if the file changed on disk after you started editing, Save asks whether to keep your version or load the one on disk.
- **+ New page** creates a new `.md` file (use `/` for folders, for example `guide/caching`) and never replaces an existing file: it adds `-2`, `-3`, … instead.

The workspace renders markdown with [markdown-it](https://github.com/markdown-it/markdown-it) and cleans the HTML with [DOMPurify](https://github.com/cure53/DOMPurify), so a file's scripts never run, and reads `.md-beauty.yml` with [js-yaml](https://github.com/nodeca/js-yaml). It adds the same md-beauty extras on top. The three libraries ship with the theme (`theme/assets/vendor/`, each with its license header), so nothing loads from other sites.

## Browser extension (Chrome / Edge)

The extension carries the whole workspace, so it works offline and loads nothing from this site:

- **Toolbar button:** opens the workspace in a tab (open folders and files, edit, save).
- **`.md` files in tabs:** open a link to a `.md` file (for example a raw file on GitHub) and it shows in md-beauty style, with the table of contents, dark mode and **Edit**. Links to other `.md` files keep working. Back returns to the page you came from. Only plain text files are changed; a website's own HTML page is left alone.
- **Files on your computer** (`file:///…/notes.md`): turn on **Allow access to file URLs** in the extension's details (the workspace page has a button for it).

**Install it before it's in the stores:** download the code, then run `python extension/build.py` (it needs md-beauty: `pip install .`). In Chrome open `chrome://extensions`, or in Edge `edge://extensions`, turn on **Developer mode**, click **Load unpacked** and choose `extension/dist`. The build also writes `extension/md-beauty-extension-<version>.zip`, the file you upload to the Chrome Web Store and to Edge Add-ons. Each push to `main` builds the same zip as a download on the Actions run.

What the browser asks you to allow: reading `.md` addresses (to show them in this style) and session storage (to keep the shown file while the tab is open). Nothing is sent anywhere.

To add a workspace page to your own md-beauty site, create a page with this front matter. Its text shows under the buttons, and the build adds the app manifest and offline support:

```markdown
---
template: md-beauty-workspace.html
title: Workspace
heading: Read and edit your markdown   # optional big title
---
```

## Reading controls

The article is the main part of the page. On large screens the text grows on its own, and you can give the article almost the whole screen:

| Button | Key | What it does |
|---|---|---|
| Left-panel icon | `[` | Show/hide the left sidebar |
| Right-panel icon | `]` | Show/hide the table of contents |
| | `\` | Focus mode: hide or show both |
| **A−** / **A+** | `-` / `=` | Smaller / bigger text (80–300%), only in the article |
| | `0` | Reset the text size |

Your choices are saved in the browser and stay the same on every page.

## What you get from plain markdown

| You write | You see |
|---|---|
| `> **Note:** ...` or any `> **Label:** ...` | Blue info callout |
| `> **Tip:** ...`, `> **Takeaway:** ...` | Teal tip callout |
| `> **Trap:** ...`, `> **Warning:** ...`, `> **Don't ...:**` | Red warning callout |
| `> [!NOTE]`, `> [!TIP]`, `> [!WARNING]` | The same callouts, GitHub style |
| `` `[MUST]` `` `` `[IMPORTANT]` `` `` `[ARCHITECT]` `` `` `[DEEP]` `` | Colored tag pills |
| `<details><summary>Answer</summary> ... </details>` | Collapsible answer card (markdown inside works) |
| `**Interview line:** ...` | Highlighted paragraph |
| Folders with a `README.md` | Sidebar sections named after the README's first heading |

It also fixes the places where GitHub and MkDocs read markdown differently. Lists with 2- or 3-space indents keep their numbering and nesting, a list right after a paragraph still renders as a list, and `#anchor` links use GitHub's heading ids.

![md-beauty dark mode](docs/screenshot-dark.png)

## Optional settings

Put a `.md-beauty.yml` in the folder you serve:

```yaml
title: System Design Notes        # site name
order: [plan.md, learning, labs]  # top-level order in the sidebar
sections:                         # rename sidebar sections (folder path -> title)
  learning: Learning Path
pages:                            # rename pages (file path -> title)
  plan.md: Study Plan
exclude:                          # gitignore-style patterns to leave out
  - /drafts/**
```

## Try the demo

```bash
git clone https://github.com/engmhmoud/md-beauty.git && cd md-beauty
docker build -t md-beauty . && docker run --rm -p 127.0.0.1:8000:8000 -v "$PWD/examples/demo":/docs md-beauty serve .
```

## How it works

md-beauty generates a [MkDocs](https://www.mkdocs.org/) config on the fly and runs it with [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/), plus:

- `src/md_beauty/hooks.py`: markdown fixes, callouts, tags, sidebar names
- `src/md_beauty/theme/`: the CSS (Open Sans, teal accent, light and dark), the reading controls, and the workspace (`md-beauty-workspace.js`, `sw.js` for offline use)
- `extension/`: the browser extension. `build.py` builds the workspace page with md-beauty and moves its inline scripts into files, because extension pages only run script files; `src/view.js` hands `.md` tabs to the workspace

Run the tests with `pip install -e ".[test]" && pytest`.

## License

MIT
