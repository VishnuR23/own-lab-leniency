# Does a model go easier on its own lab?

If AI labs use their own models to check their safety promises, a model that is softer on its maker would be a hidden conflict of interest. This project gives four models 40 invented compliance cases and changes only the company name.

**Paper:** [paper/own_lab_leniency.pdf](paper/own_lab_leniency.pdf)

![Main result](figures/fig1_interaction.png)

- **No sign of leniency.** The main comparison is +1.9 points (95% interval -1.2 to +5.6). A negative number would mean a model goes easier on its own lab.
- **The test can detect strong bias.** When judges are told to favour their own lab, the same number is -19.4 (-31.9 to -8.8). This check was added after the main result.
- **A made-up lab is a misleading baseline.** Claude Haiku 5.5 was harsher on the invented lab than on all three real ones.

Limits: 40 scenarios, two model developers, and only four scenarios move the main result. All scenarios are invented, and none describes a real event at a real company.

## What is here

- `paper/`: the paper (PDF) and the script that builds it
- `PLAN.md`: hypotheses and analysis, written before any API call (not registered with an outside service)
- `CHANGES.md`: everything that changed after that
- `data/`: the 40 scenarios and prompts
- `cache/`: every model reply, with its prompt, token counts and cost
- `results/`: parsed replies and `analysis.json`

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main 3.5
python control.py
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys and costs nothing. If you change a prompt, new calls are made. For those, set `ANTHROPIC_API_KEY` and `OPENAI_API_KEY` in your environment or in a `.env` file. The number after `main` is a spending limit in dollars.

## Disclosure

Claude, an AI model made by Anthropic, wrote the scenarios, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models. The labels have not been checked by a second reader.
