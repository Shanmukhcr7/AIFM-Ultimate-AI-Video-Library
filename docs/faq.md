# Frequently Asked Questions (FAQ)

### 1. Why does this library have 3 model-specific prompts per concept?
Happy Wan, Seedance, and Kling have different architectures (e.g., Wan's I2V/MoE pipeline, Seedance's multi-shot and native audio-visual tagging, Kling's Motion Control and Start/End frame keyframing). Adapting the prompt to each model's strengths yields significantly better results than copy-pasting one generic string.

### 2. Are all 5,000 concepts already completed?
No. We build this library in controlled, quality-checked batches (10–20 concepts at a time per category) and report honest, automated progress counts in `README.md` and `data/progress.json`.

### 3. Can beginners use this without paid AI coding tools?
Yes! Every concept is standalone, human-readable Markdown with step-by-step `How to Generate` instructions. AI skills in `skills/` are an optional bonus for AI-assisted workflows.

### 4. Why are some prompts marked `Optimised but untested`?
We never fabricate test results. A prompt is only marked `Tested` after a real generation run is documented with model version, settings, and observed output.
