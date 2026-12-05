# Live Liner Notes — Smart Bundle
Featuring Andy Koh · Taking the Long Way

# What is a 'smart bundle'
This is based on a term or phrase used by Dave Winer in a podcast with Jeff Jarvis 

## Make it yours
Use this template to create a repository. In Settings → Pages, select GitHub Actions as the source. Open Actions and run Publish Live Liner Notes once. Edit welcome.md and the other Markdown pages using GitHub's pencil editor. Paste your own images on their own lines and commit. The workflow stores supported images locally and publishes the site to your github address.

Upload your own authorized WAV to music/ and set the Audio link in welcome.md. The player has no visible download button, but public media is not download-proof. Set the JOIN DROP link when your drop opens. Replace all showcase content with your own authorized materials before publishing your own edition.

Andy showcase content is not a grant of redistribution rights. The supplied recording is authorized for this demonstration according to the operator; independent rights verification has not been performed.

[Welcome](welcome.md)

## Download and enjoy offline
On the published homepage, choose **Download Smart Bundle** (not GitHub's source ZIP). Extract the entire archive and double-click index.html. The finished pages, local images, Markdown and data files work without a connection. External services and media not authorized for offline redistribution require an Internet connection or are omitted.

## Customize and publish your own edition
Keep the extracted folder together. Edit Markdown using any text editor; Obsidian is optional. Replace the sample artwork, text, audio and links with your own authorized content. To rebuild locally, install Python 3.10+ and the renderer once (`python -m pip install mistune==3.1.3`), then run `python build-html.py`; open `_site/index.html`. No Internet is needed for the rebuild after installing the dependency if media are already local. Pasted GitHub attachment URLs require online localization via the workflow; local images should use relative paths.

For publishing, either use the GitHub template and upload your customized source files, or create an empty repository and push the extracted folder with Git (including the hidden .github/workflows directory). Do not upload private files or credentials. Keep generated HTML if you want; the publisher rebuilds it from Markdown. Enable Pages → GitHub Actions, then run Publish Live Liner Notes once. Subsequent commits publish automatically. The downloaded archive is built automatically with each publication. Audio is excluded from the ZIP by default; change bundle-policy.json only if you have redistribution permission for all music files. The public website may still play authorized audio.

[Open Web Toolkit](toolkit.md) · [DirTree](dirtree.html)

## Resize an image
Add `|small`, `|medium`, `|large`, or a numeric pixel width (1–2000) to the end of its Markdown image description, inside the square brackets. Example: `![My photo|300](images/photo.jpg)`. Small, medium and large mean 35%, 65% and 100% of the content width. Images stay proportional and never exceed the available width. The homepage cover keeps its responsive hero layout. Other Markdown readers may ignore the size suffix. Commit the edit; no Python command is needed on GitHub.

## Homepage editing
Edit `welcome.md` using ordinary Markdown links, bold, italics and multiple paragraphs. Keep the first heading as the title and first bold line as the subtitle. For the top audio player upload authorized audio into `music/` and use `[Audio](music/your-file.wav)` (MP3 also supported). The player has no download control, but publicly hosted audio is not download-proof. The sample, if present, is an original demonstration track, not an Andy Koh recording.
