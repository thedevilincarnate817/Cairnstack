# Cairnstack

Daily cyber security news at https://cairnstack.uk. A static [Hugo](https://gohugo.io) site, hosted on GitHub Pages.

## How it works

`.github/workflows/publish.yml` runs three times a day and on every change to `main`. It:

1. runs `tools/collect.py`, which files new headlines in `content/briefing/`, one page per day
2. builds the site with Hugo
3. deploys it to GitHub Pages

## Editing

Go to `/admin/` and sign in with a fine-grained GitHub token limited to this repository, with **Contents: read and write**. Every save is a commit, and goes live in a few minutes.

- **News stories**: your own articles. New stories start as drafts; switch Draft off to publish
- **Daily briefings**: add your take, or hide a headline
- **News sources**: add or remove feeds

## Running it locally

    python3 tools/collect.py
    tools/fetch-cms.sh
    hugo server
