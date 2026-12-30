# Does a model go easier on its own lab?

**We found no sign that AI models go easier on the company that made them.**

If AI labs use their own models to check their safety promises, a model that is softer on its maker would be a hidden conflict of interest. We gave four AI models 40 invented compliance cases and changed only the company's name.

[Read the paper (PDF)](paper/own_lab_leniency.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## No sign of leniency

The main result is +1.9 points (95% interval -1.2 to +5.6). A negative number would mean that models go easier on their own lab. To check that the test can find bias, we told the models to favour their own lab. The number then fell to -19.4.

<img src="figures/fig1_interaction.png" alt="No sign of leniency" width="680">

*Zero means no difference. The orange dot is what strong bias looks like in this test.*

## A made-up lab is a misleading comparison

Haiku was harsher on an invented lab than on all three real ones. A study that compared only "real" with "made-up" could have mistaken this for favouritism.

<img src="figures/fig2_names.png" alt="A made-up lab is a misleading comparison" width="680">

*How likely each model thought a breach was, by company name. Orange marks the model's own maker.*

## Limits

40 scenarios, two model developers, and only four scenarios move the main result. All scenarios are invented, and none describes a real event at a real company.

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

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
