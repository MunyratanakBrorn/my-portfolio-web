# My Hub

A 5-page personal portfolio (Home, Shop, Projects, Skills, About) with a dark charcoal theme, a light-red accent, a typing terminal on the home page and an animated circuit-grid background. Built with FastAPI and Jinja2.

## Run locally

```bash
conda create -n my-hub python=3.12 -y
conda activate my-hub
pip install -r requirements.txt
uvicorn main:app --reload
```

Open http://127.0.0.1:8000

## Edit your content

Everything you see on the site lives in `content.py`: name, headline, terminal lines, stats, shop items, projects, skills, About text and social links.

- `SHOP_URL` at the top is your big shop website. Change it once and every shop link follows.
- Replace the placeholder stats and the "yourname" text with your own.

## Change the look

Colors are variables at the top of `static/style.css`. To try another accent color, change `--accent`, `--accent-hover` and `--accent-soft` (the `rgba` one). Fonts are loaded in `templates/base.html`.

## Deploy for free

Push this folder to a GitHub repo, then use any of these:

- **Render**: New > Blueprint (reads `render.yaml`) or New > Web Service. The free plan sleeps after inactivity, so the first visit can be slow.
- **Railway / Koyeb / Fly.io**: they detect the `Dockerfile` automatically.
- **Heroku-style hosts**: the `Procfile` is included.
- **Hugging Face Spaces** (Docker): works with the `Dockerfile`; set the port to 8000 in the Space settings.

Free-tier limits change often, so check each host's current terms.
