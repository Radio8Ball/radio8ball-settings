# Radio8Ball app settings

Public settings the Radio8Ball iPhone app reads. Nothing private belongs here.

## Change the pinned episode (the first thing the player plays)

1. Open the **Actions** tab of this repository.
2. Click **Pin episode** on the left.
3. Click **Run workflow**, type the episode number (for example `618`) or `newest`, and click the green **Run workflow** button.

About a minute later `pinned.json` is updated, and the app plays that episode the next time it opens.
Episode numbers are the ones in the podcast feed (1 to 669 as of November 2026).

## Song link page (listen.radio8ballapi.com)

This repo is also served by GitHub Pages at https://listen.radio8ballapi.com:

- `song/index.html` is the page a shared song link opens. Free songs play on the page; songs for sale
  show "Listen in the app" and "Buy in the app". People who have the app go straight to the song in the app.
- `.well-known/apple-app-site-association` tells iPhones that `/song/` links belong to the Radio8Ball app.
- `CNAME` holds the web address. Don't delete it.
