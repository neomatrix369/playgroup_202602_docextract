"""Cerebras model registry.

Direct provider integration for Cerebras Inference Cloud (OpenAI-compatible API at
https://api.cerebras.ai/v1). Model short names use the `cerebras-*` prefix, e.g.
`cerebras-llama3.1-8b`, where the suffix is the Cerebras model id.

Entries are generated from the live model list by `sync_cerebras_models.py --write`.
Existing entries are never overwritten or removed by the sync; edit pricing and tier
by hand once confirmed on https://www.cerebras.ai/pricing. Pricing is USD per 1M tokens.
Until confirmed, price_in/price_out stay 0 and tier stays "unknown".
"""

CEREBRAS_MODELS: dict[str, dict] = {
    "cerebras-gpt-oss-120b": {
        "model": 'gpt-oss-120b',
        "multimodal": False,
        "modalities": ['text'],
        "tier": 'unknown',
        "price_in": 0,
        "price_out": 0,
        "ctx": None,
        "thinking_level": None,
        "notes": 'Auto-added from Cerebras /v1/models; pricing and context to be confirmed',
    },
    "cerebras-qwen-3.8-27b": {
        "model": 'qwen-3.8-27b',
        "multimodal": False,
        "modalities": ['text'],
        "tier": 'unknown',
        "price_in": 0,
        "price_out": 0,
        "ctx": None,
        "thinking_level": None,
        "notes": 'Auto-added from Cerebras /v1/models; pricing and context to be confirmed',
    },
}
