# SDInterior website

Static website. `site/` is the published folder and is already built.

## 1. Push to GitHub
Create an empty repository, then replace the example address:

    git remote set-url origin https://github.com/YOUR-USERNAME/sd-interior.git
    git push -u origin main

## 2. Connect Cloudflare (once)
Workers & Pages > Create application > Import a repository, and pick the repository.
Keep the project name `sd-interior` and the deploy command `npx wrangler deploy`. Leave the build command empty
and add no variables: `wrangler.jsonc` runs the build. Every push to `main` then redeploys.

## Settings: `site.config.json`
Domain, phone, email, address and states served. Edit, commit and push.
Set `"domain"` (for example `https://www.yourdomain.in`) and add it under the Worker's Domains & Routes.
The domain adds canonical tags, sharing images and `sitemap.xml`, so set it before asking Google to index.

## 3. Google
Add the domain in Search Console and submit `/sitemap.xml`. Create a Google Business Profile with the
same name, address and phone number.

## Preview on your computer
Run `python preview.py` (`python3` on Mac or Linux). Opening the `.html` files directly shows no styling.

## Editing
Business details are in `site.config.json`. Services and project text are at the top of `build.py`. After editing, run `python3 build.py`, commit and push.
Do not edit the `.html` files by hand.

## Before launch
Confirm with the client the photo labels and project descriptions (written from the photos), and that the
name, phone, email and address may be public.
