"""Configuration values for Local Model Coding."""

from __future__ import annotations

OLLAMA_KEEP_ALIVE = "20m"
OLLAMA_NUM_CTX = 8192
OLLAMA_NUM_PREDICT = 4096

LOCAL_MODELS: tuple[str, ...] = ("gemma4:12b",)

GRANITE_LOCAL_MODELS: tuple[str, ...] = (
    "granite3.2:2b",
    "granite3.3:8b",
    "granite4.1:3b",
    "granite4.1:8b",
    "granite4.1:30b-q2_K",
)

QWEN_LOCAL_MODELS: tuple[str, ...] = (
    "qwen3:0.6b",
    "qwen3:1.7b",
    "qwen3:4b",
    "qwen3:8b",
    "qwen3:14b",
)

GEMMA_LOCAL_MODELS: tuple[str, ...] = (
    "gemma3:270m",
    "gemma3:1b",
    "gemma3:4b",
    "gemma3:12b",
    "gemma4:e2b-it-qat",
    "gemma4:e2b-it-q4_K_M",
    "gemma4:e2b-it-q8_0",
    "gemma4:e2b-it-bf16",
    "gemma4:e4b-it-qat",
    "gemma4:e4b-it-q4_K_M",
    "gemma4:e4b-it-q8_0",
    "gemma4:e4b-it-bf16",
    "gemma4:12b",
)

LLAMA_LOCAL_MODELS: tuple[str, ...] = (
    "llama3.2:1b",
    "llama3.2:3b",
    "llama3.1:8b",
)

MINISTRAL_LOCAL_MODELS: tuple[str, ...] = (
    "ministral-3:3b",
    "ministral-3:8b",
    "ministral-3:14b",
)

PHI_LOCAL_MODELS: tuple[str, ...] = (
    "phi4:latest",
    "phi4-mini-reasoning:latest",
    "phi4-mini:latest",
)

SMOLLM_LOCAL_MODELS: tuple[str, ...] = (
    "smollm2:135m",
    "smollm2:360m",
    "smollm2:1.7b",
)

DEEPSEEK_REASONING_LOCAL_MODELS: tuple[str, ...] = (
    "deepseek-r1:1.5b",
    "deepseek-r1:7b",
    "deepseek-r1:8b",
    "deepseek-r1:14b",
)

FALCON_LOCAL_MODELS: tuple[str, ...] = (
    "falcon3:1b",
    "falcon3:3b",
    "falcon3:7b",
    "falcon3:10b",
)

EXAONE_LOCAL_MODELS: tuple[str, ...] = (
    "exaone3.5:2.4b",
    "exaone3.5:7.8b",
    "exaone-deep:2.4b",
    "exaone-deep:7.8b",
)

OLMO_LOCAL_MODELS: tuple[str, ...] = (
    "olmo2:7b",
    "olmo2:13b",
    "olmo-3:7b",
)

TULU_LOCAL_MODELS: tuple[str, ...] = ("tulu3:8b",)

AI21_LOCAL_MODELS: tuple[str, ...] = ("hrbrmstr/jamba",)

OPENAI_LOCAL_MODELS: tuple[str, ...] = ("gpt-oss:20b",)

OPENAI_EVALUATOR_MODEL = "gpt-5"
