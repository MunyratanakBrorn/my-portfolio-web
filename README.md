# My Hub

My personal portfolio web with built with FastAPI and Jinja2.

## Run locally
From the projectroot

```bash
conda env create -f environment.yml python=3.12 -y
conda activate my-hub-env
uvicorn main:app --reload
```

Open http://127.0.0.1:8000
