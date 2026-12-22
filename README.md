# PLO 3-bet pot flop trainer

Static site: `index.html` (React 18, htm and three.js r159 from CDN, no build step) and `data.json`.
Sounds are synthesised in the browser, so there are no audio files. XP, levels and results are kept in the visitor's browser (localStorage).

## Run locally
    npm run dev        # serves on http://localhost:3000 (opening index.html directly won't load data.json)

## Update the data
1. Paste the sheet into the matching file in `data/` (tab-separated, same columns).
2. `npm run data` to rebuild `data.json`.
3. Commit and push; Vercel redeploys.

## Deploy to Vercel
- GitHub: push this folder to a repo, then vercel.com → Add New → Project → import the repo.
  Framework preset: Other. Build command: none. Output directory: `.` (leave default).
- CLI: `npx vercel` (preview) then `npx vercel --prod`.

## Deploy to Render
- Push this folder to a repo, then Render: New -> Static Site, build command `echo ok`, publish directory `.`
