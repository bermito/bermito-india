# Bermito.in

Bermito.in is the home of the Coffee Journal, the Kozhikode roastery story and two routes to order coffee. Bermito.com handles home orders. Ploomi.in handles wholesale, café supply and sample requests.

## Publish

The production branch is main. The site uses committed HTML and local assets. Running `node build.js` validates the key links and copies the current website into `public/`. Use this output directory on the host. There are no external build dependencies or secrets. The Vercel configuration sets up permanent redirects for the former classic and descent pages.

Run `npm test` with Node.js 20 or newer and Python 3.10 or newer. Run `npm start` for a local static preview on port 4173. Redirects require the production host. After a release, check the live homepage, both brand destinations, the Journal and https://www.bermito.in/sitemap.xml.

## Edit

- Edit stories in `tools/journal.py`. Preserve each published slug. Include the writer or team responsible and use real publication dates. The first seven stories use the launch date. For a new story, set its published field to the actual local date in YYYY-MM-DD format. Set modified on substantial revisions.
- Add each cover under `assets/` and a compact WebP preview under `assets/thumbs/{slug}.webp`. Keep the original proportions. Provide descriptive alt text.
- Edit shared page templates, navigation, article metadata, RSS and sitemap output in `tools/generate.py`. Edit the visual design in `assets/site.css` and interactions in `assets/site.js`.
- Run `npm run generate`, then `npm test`. Commit the changed source and generated pages, RSS, search index, assets and sitemap together. Keep the generated public folder out of Git.
- The original immersive experience remains in Git history. Its retired scripts and artwork are excluded from the deployment.
