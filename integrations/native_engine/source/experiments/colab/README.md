# Run the final pilot in Colab

Two small notebooks use the exact final packages under `../packages/`:

- `Sarj_API_v2.ipynb`: fresh CPU setup, API smoke, then 10 tasks each for Luna 6 and Sol 6.1. It does not need the older v1 workflow.
- `Sarj_Local_Models.ipynb`: the pinned Python/vLLM environment, then Qwen3-8B or ALLaM-7B on an A100 40GB. Select the model in Cell 2. The shipped helpers stop a verified previous Sarj server before loading the replacement.

From the repository root, build the three upload archives:

```bash
python3 experiments/colab/build_uploads.py --output /tmp/sarj-colab-uploads
```

Open the desired notebook in Colab and run its cells in order. Upload the requested ZIP from `/tmp/sarj-colab-uploads`. The builder uses only files covered by each existing manifest, preserves their contents and produces reproducible archive hashes checked by the notebooks. Existing destination ZIPs are never overwritten; choose a new output directory when rebuilding.

Add `OPENAI_API_KEY` to Colab Secrets; local models may also need `HF_TOKEN`. Credentials stay in memory and are not included in exports. Download the results ZIP before ending the Colab session. Keep the API cost ledger when rerunning within the same runtime.

The API runner retains the prices and model IDs recorded on 2026-10-25; review current access/prices before another paid run. Both notebooks run one MSA trial per task, preserve original limits and record raw inputs/outputs. A final answer is not a passing score. Content review and the documented calibration limitations still apply.

These are new convenience entrypoints around unchanged, previously used packages. Offline packaging/extraction checks validate them; a fresh cloud installation and paid/GPU execution have not been repeated for this cleanup.

Offline entrypoint checks:

```bash
python3 -m unittest discover -s experiments/colab -p 'test_*.py' -v
```
