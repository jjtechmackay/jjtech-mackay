# Repository and live website

## Two separate places

- **GitHub repository:** public business presentation, photos, videos and a reference copy of website code.
- **Live website:** https://jjtechmackay.com and https://www.jjtechmackay.com, hosted separately through ChatGPT Sites.

Changes committed to this repository do not update the live website. No automatic publishing workflow, deployment token or DNS migration is configured.

## Show the repository to clients

Share the repository's main page. It includes business details, event photos, clickable video previews, contact links and the official website link.

## Add media to the repository

Upload approved files to `site/assets/` and update `README.md` if you want them featured on the repository's main page. See `MEDIA_GUIDE.md`.

To add those files to the live website as well, request that website update separately. A repository upload alone does not publish them to the website.

## Optional local reference preview

```sh
python scripts/build.py
python -m http.server 8000 --directory build
```

The build validates local links and media references, and automatically includes new media in a local preview. It does not upload or publish anything.

## Optional repository name and About details

Suggested repository name: `jjtech-mackay-website`.

The owner may rename it under **Settings → General → Repository name → Rename**. Renaming is optional; the current repository remains usable. No repository rename has been performed as part of this setup.

Suggested About description:

> JJTECH Mackay: LED screen hire, installation and live event visuals. Business showcase, event gallery and website reference files.

Suggested Website field: `https://jjtechmackay.com`

Suggested topics: `jjtech`, `mackay`, `led-screen`, `event-visuals`, `static-website`.
