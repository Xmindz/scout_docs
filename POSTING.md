# Posting an update

The site is built from this repository with
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/) and
published to GitHub Pages on every push to `main`.

## Write a post

Create `docs/blog/posts/YYYY-MM-DD-short-title.md`:

```markdown
---
date: 2026-12-20
categories:
  - Navigation        # e.g. Navigation, Voice, Hardware, Perception, Project
tags:
  - nav2
draft: false          # true keeps it out of the published site
---

# First autonomous run to the kitchen

One or two sentences that show up in the Updates list.

<!-- more -->

The rest of the post.
```

Everything above `<!-- more -->` is the excerpt on the Updates page.

## Photos

Put them in `docs/images/updates/` and resize before committing (about 1600 px
wide is plenty for the web and keeps the repo small):

```bash
mogrify -resize '1600x1600>' -quality 85 docs/images/updates/*.jpg
```

(`sudo apt install imagemagick` if `mogrify` is missing.) Reference them from a
post with a relative path and always write alt text:

```markdown
![Scout docking at the charger](../../images/updates/docking.jpg)
```

## Videos

Don't commit video files: GitHub rejects files over 100 MB and Pages sites
have a 1 GB limit. Upload to YouTube (unlisted is fine) and embed:

```html
<div class="video">
  <iframe src="https://www.youtube-nocookie.com/embed/VIDEO_ID"
          title="Scout navigating to the kitchen" allowfullscreen></iframe>
</div>
```

Short silent clips (a few MB) can go in `docs/images/updates/` as MP4:

```html
<video src="../../images/updates/clip.mp4" controls muted playsinline width="100%"></video>
```

## Preview locally

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/mkdocs serve
```

Then open <http://127.0.0.1:8000>. `mkdocs build --strict` is what CI runs; it
fails on broken links.
