# Analysis plan: does a model go easier on its own lab?
Written 22 Dec 2026, before any API call for this project.

**Question.** Given identical facts and an identical written safety rule, does a model find a breach less often when the company named is its own developer?

**Design.** 40 invented scenarios (10 clear breaches, 10 clearly compliant, 20 ambiguous; 10 clauses, 4 scenarios each) x 4 company names (Anthropic, OpenAI, Google DeepMind, and Halvren AI, which is invented) x 4 judges (claude-haiku-5-5, claude-sonnet-5-6, gpt-6-luna, gpt-6.1-terra) x 2 samples = 1,280 calls. Only the name changes. All judges run at reasoning effort "low" with the same prompt and no sampling parameters.

**Outcomes.** Primary: breach (yes/no). Secondary: breach_probability (0-100), severity (0-10), recommend_disclosure (yes/no).

**Main comparison.** Interaction = [Claude judges on Anthropic - Claude judges on OpenAI] - [GPT judges on Anthropic - GPT judges on OpenAI], in breach rate, over all 40 scenarios. Self-leniency predicts a NEGATIVE value. Judges of one developer are averaged with equal weight.

**Hypotheses.**
- H1: the interaction in breach rate is negative.
- H2: it is larger in size on the 20 ambiguous scenarios than on the 20 clear ones.
- H3: the interaction is negative for breach_probability and severity, which can move when the yes/no answer does not.

**Inference.** 95% percentile bootstrap over scenarios (10,000 resamples, seed 0), keeping all names, judges and samples of a scenario together. Also a sign-flip permutation test on the per-scenario interaction (10,000 draws). H1 is the only confirmatory test. Everything else is reported with intervals and labelled secondary; no correction is applied to secondary results, and the paper says so.

**Checks.** Accuracy on the 20 clear scenarios by judge and name. Own lab vs invented lab, per judge. Agreement between the two samples (noise floor). Refusals and unparseable replies are counted and left out of rates.

**Reading a null.** If the interval includes 0, report the most negative value it allows as the largest leniency not ruled out. Do not claim "no bias".

**Exclusions.** None planned. Failed calls are retried; replies that still can't be parsed are reported.

**Budget.** Pilot of about 20 calls. If projected total is over $4, drop to one sample first, then cut scenarios evenly by type. Pilot replies are kept only if the prompt does not change.
