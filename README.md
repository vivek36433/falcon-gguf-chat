# Falcon GGUF Chat

A minimal **Streamlit + llama-cpp-python** app for running a local **GGUF Falcon model** with a ChatGPT-style interface — fully offline.

---

## Requirements

```bash
pip install streamlit llama-cpp-python
```

For GPU (CUDA):

```bash
CMAKE_ARGS="-DLLAMA_CUBLAS=on" pip install llama-cpp-python --force-reinstall --no-cache-dir
```

---

## Setup

1. Download a GGUF model (e.g., `Falcon3-3B-Instruct-q4_k_m.gguf`).
2. Place it in the project folder.
3. Update:

```python
MODEL_PATH = "Falcon3-3B-Instruct-q4_k_m.gguf"
USE_GPU = False
```

---

## Run

```bash
streamlit run main.py
```

Open: [http://localhost:8501](http://localhost:8501)

---

## Key Settings

* `n_ctx` – context size
* `n_threads` – CPU threads
* `n_gpu_layers` – set `-1` for full GPU
* `temperature`, `top_p`, `max_tokens` – control generation

---

Runs fully local. No API key required.

