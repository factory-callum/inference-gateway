# inference-gateway

HTTP service that serves the `sentiment-v2` model.

## Endpoints

| Method | Path | Body | Response |
| --- | --- | --- | --- |
| `POST` | `/v1/models/sentiment/predict` | `{"text": "..."}` | `{"label", "score", "model_version"}` |
| `GET` | `/healthz` | | `{"status": "ok"}` |

## SLO

p99 latency for `POST /v1/models/sentiment/predict` stays under **500 ms**.

## Run locally

```sh
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Test

```sh
pytest                  # functional tests
python -m scripts.bench # p50/p99 latency against the SLO
```
