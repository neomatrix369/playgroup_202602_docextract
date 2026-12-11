"""Cerebras model registry.

Direct provider integration for Cerebras Inference Cloud (OpenAI-compatible API at
https://api.cerebras.ai/v1). Model short names use the `cerebras-*` prefix, e.g.
`cerebras-llama3.1-8b`, where the suffix is the Cerebras model id.

Entries are generated from the live model list by `sync_cerebras_models.py --write`.
Existing entries are never overwritten or removed by the sync; edit pricing and tier
by hand once confirmed on https://www.cerebras.ai/pricing. Pricing is USD per 1M tokens.
Until confirmed, price_in/price_out stay 0 and tier stays "unknown".
"""

CEREBRAS_MODELS: dict[str, dict] = {}
