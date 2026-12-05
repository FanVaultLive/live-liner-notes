# Live Liner Notes — Smart Bundle

**Your Music. Your Content. Your Website.**

Live Liner Notes is an experiment in Open Fandom — giving musicians new ways to share their music, stories, artwork and experiences while maintaining control of their own content.

## What is a Smart Bundle?

Inspired by a term used by Dave Winer in a podcast with Jeff Jarvis, a Smart Bundle is a portable collection of content, media and publishing tools.

You can enjoy it offline, customize it or turn it into your own independently published website.

THESE INSTRUCTIONS ARE FOR GUIDANCE AND ARE FOR DEMONSTRATION PURPOSES ONLY OF HOW THE SMART BUNDLE WOULD WORK.   
TESTING PURPOSES ONLY,  YOU ARE FREE TO TRY.  ANY QUESTIONS EMAIL puckettbrian@gmail.com

## 1. Download and Enjoy

- Visit the [Live Liner Notes website](https://fanvaultlive.github.io/live-liner-notes/).
- Select **Download Smart Bundle** at the bottom of the homepage.
- Extract the entire ZIP file into a folder on your computer.
- Double-click `index.html` to open it in your browser.

No account, software installation or Internet connection is required to enjoy the included offline content. External links and online-only media require an Internet connection.

## 2. Make It Yours

Want your own Live Liner Notes website? GitHub provides the tools to edit, manage and publish your content.

- Create a free [GitHub account](https://github.com/) if you don't already have one.
- Open the [Live Liner Notes template](https://github.com/FanVaultLive/live-liner-notes).
- Click **Use this template** and create your own repository.
- Open your repository's **Settings → Pages**.
- Select **GitHub Actions** as the publishing source.
- Open **Actions**, select **Publish Live Liner Notes** and click **Run workflow**.

Once publishing succeeds, GitHub Pages will provide your website address.

This is a one-time setup. Future edits to your main branch automatically trigger publishing.

## 3. Edit, Copy, Paste and Publish

You don't need to know HTML or write computer code to update your website.

1. Open your GitHub repository.
2. Select the Markdown (.md) file you want to edit.
3. Click the pencil icon.
4. Add or change your text.
5. Copy an image or take a screenshot.
6. Place your cursor on a new, empty line and paste the image using Ctrl+V (Windows) or Command+V (Mac).
7. GitHub uploads the image and inserts its reference into your document.
8. Click **Commit changes**.

That's it!

The Smart Bundle publishing system automatically:

- Processes supported pasted images.
- Converts Markdown into HTML.
- Updates your website.
- Generates a new downloadable Smart Bundle ZIP.
- Updates your DirTree and provenance manifest.

Copies of supported pasted images are included in the published website and ZIP bundle.

Your website and download addresses remain the same as you update your content.

**Edit. Commit. Publish. Share.**

## 4. What Can You Edit?

All the main content is stored in simple Markdown files.

| File | Content |
|---|---|
| welcome.md | Homepage and introduction |
| track-list.md | Music and album tracks |
| liner-notes.md | Stories behind the music |
| artist.md | Meet the artist |
| gallery.md | Photographs and artwork |
| cards/index.md | Collectible cards |
| backstage/index.md | Backstage experiences |
| follow.md | Follow, subscribe and respond |
| credits.md | Credits and provenance |
| toolkit.md | Open Web Toolkit |
| README.md | This instruction guide |

Replace the example content with your own music, photographs, stories and links.

## 5. Simple Markdown Formatting

Markdown is an easy way to format text without writing HTML.

- Headings: Begin a line with `#` or `##`
- Bold: `**Your text**`
- Italics: `*Your text*`
- Links: `[My Website](https://example.com)`
- Images: `![My Photo](images/photo.jpg)`

On the homepage, keep the first heading as your title and the first bold line as your subtitle.

You can learn more at [CommonMark's Markdown Quick Reference](https://commonmark.org/help/).

## 6. Resize Your Images

You can control image sizes by adding a size instruction to the Markdown image description.

Examples:

- `![My Photo|small](images/photo.jpg)`
- `![My Photo|medium](images/photo.jpg)`
- `![My Photo|large](images/photo.jpg)`
- `![My Photo|300](images/photo.jpg)`

Small, medium and large represent 35%, 65% and 100% of the available content width. You can also specify a pixel width from 1 to 2000.

Images retain their original proportions. The homepage cover artwork automatically adjusts to the screen.

Supported pasted image formats include PNG, JPEG, WebP and GIF.

## 7. Add Your Own Music

Unfortunately, github as far as I can understand is not conducive hosting audio files.  Links no problem but hosting audio files must be done using FanVault outside of Github.  We are working on a way for audio files in FanVault to be shared inside a streaming player.  Whereas not completeThe whole point of music fandom is to hear music.  FanVault handles that in game environment and a sound file could 

Upload an authorized WAV or MP3 audio file into the `music/` folder of your repository.

Add a line like this to `welcome.md`:

`[Audio](music/my-song.wav)`

The filename must match your uploaded recording.

The homepage audio player will automatically use the recording when your site is published.

Audio is excluded from the downloadable ZIP by default. For musicians that want to bundle sound files in their zip is done by request

## 8. Connect With Your Fans

Live Liner Notes can operate independently or connect to FanVault.Live.

- Promote your music and upcoming releases.
- Share photographs, stories and album artwork.
- Distribute collectible cards and memorabilia.
- Invite fans to participate in FanVault Drops.
- Share approved artist-to-fan experiences.
- Connect fans through open-web publishing and conversation tools.

When your FanVault Drop is available, add your JOIN DROP link to `welcome.md`:

`[JOIN DROP](https://your-drop-address)`

Replace the example address with your actual Drop URL.

[FanVault.Live — Make Your Drop Real](https://fanvault.live/)

## 9. Explore the Open Web

The Smart Bundle includes tools and open formats that make your content portable and accessible.

- **Markdown** — simple, editable content.
- **HTML** — browser-friendly presentation.
- **DirTree** — a directory of your published files.
- **JSON** — structured data for applications and AI agents.
- **RSS** — open-web subscriptions and distribution.
- **OPML** — portable collections and outlines.
- **Provenance** — digital fingerprints for verifying file integrity.
- **ZIP** — portable, downloadable editions of your content.

Visit the [Open Web Toolkit](toolkit.md) to explore additional editors, publishing resources and open-web tools.

## 10. Your Content, Your Responsibility

Only publish photographs, recordings, artwork and other materials that you have permission to distribute.

The example artist content is provided for demonstration purposes and does not grant redistribution rights.

Never include private credentials, confidential information or private artist-to-fan conversations without appropriate permission.

The provenance manifest verifies file integrity. It does not establish authorship, copyright or ownership of a collectible.

---

# Advanced Users

The following information is optional. You do not need to understand these technical details to edit and publish through GitHub.

## Local Editing

You can edit Markdown files using:

- [Obsidian](https://obsidian.md/)
- [Notepad++](https://notepad-plus-plus.org/)
- Any plain text editor
- GitHub's built-in Markdown editor

Keep your extracted Smart Bundle folder structure intact. Use relative file paths for local images and media.

## Rebuild Your Website Locally

To regenerate HTML on your own computer, install Python 3.10 or later and the Markdown rendering dependency:

`python -m pip install mistune==3.1.3`

Then run:

`python build-html.py`

Open `_site/index.html` to view the regenerated website.

An Internet connection is not required for rebuilding after the dependency is installed, provided all media are stored locally.

GitHub attachment images require online localization. The automated GitHub publishing workflow handles this for supported public attachment URLs.

## Publish From an Extracted ZIP

Instead of using the GitHub template, you can create an empty repository and upload or push your customized bundle using Git.

Retain the publishing scripts and hidden `.github/workflows` directory.

Enable GitHub Pages with GitHub Actions as the source, then run **Publish Live Liner Notes**.

Future commits to the main branch automatically regenerate the website and downloadable Smart Bundle.

## Audio Distribution Policy

The `bundle-policy.json` file controls whether audio recordings are included in the downloadable ZIP.

The default setting excludes audio.

Only enable audio inclusion when you have permission to redistribute all included recordings.

## Provenance and Integrity

The publishing engine generates a `provenance.json` manifest containing SHA-256 digital fingerprints of packaged files.

These fingerprints can be used to verify file integrity against a trusted manifest.

## Publishing Architecture

The Smart Bundle uses Markdown, HTML, CSS, Python, Mistune and GitHub Actions. It does not require a dedicated application server or database.

The content remains portable and independent of the publishing engine.

---

**Open Fandom. Grow Your Own Web. Make Your Drop Real.**

[FanVault.Live](https://fanvault.live/) · [Open Web Toolkit](toolkit.md) · [Live Liner Notes Template](https://github.com/FanVaultLive/live-liner-notes)
