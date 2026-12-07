# SWE-bench Verified experiment

This experiment adds a frozen 20-instance subset of Harbor's public
`swebench-verified@1.0` dataset. Five instances are available for development and
integration checks. Fifteen are held out for the final comparison. `cases.csv` is
the source of truth for split membership.

The sample spans all 12 repositories represented in this Harbor dataset. It was
selected with Python's `random.Random(590)` after grouping instances by repository
and applying the quotas below. Selection happened before any agent was run.

| Repository | Instances |
| --- | ---: |
| astropy | 1 |
| django | 6 |
| matplotlib | 1 |
| mwaskom | 1 |
| pallets | 1 |
| psf | 1 |
| pydata | 1 |
| pylint-dev | 1 |
| pytest-dev | 1 |
| scikit-learn | 1 |
| sphinx-doc | 2 |
| sympy | 3 |

The selection excludes the Harbor adapter's documented infrastructure outliers:
`astropy__astropy-8872`, `astropy__astropy-7606`, `astropy__astropy-8707`,
`scikit-learn__scikit-learn-14710`, `sphinx-doc__sphinx-8595`, and
`sphinx-doc__sphinx-9711`.

## Preview and validate

Run commands from `agent_evals/`. Previewing resolves the Harbor job configuration
without starting containers or making model requests:

```sh
make swebench-preview

# PowerShell or another environment without GNU Make:
uv run --locked harbor run \
  --config experiments/swebench_verified/development.yaml \
  --print-config
```

Before using a split, verify every task with its reference patch. Oracle runs do
not make model requests, but they build or pull sizeable Docker environments:

```sh
make swebench-oracle
make swebench-oracle SWEBENCH_CONFIG=experiments/swebench_verified/held-out.yaml

# PowerShell or another environment without GNU Make:
uv run --locked harbor run \
  --config experiments/swebench_verified/development.yaml \
  --agent oracle
```

Investigate any oracle failure as infrastructure rather than counting it as an
agent failure. Record exclusions before the final model comparison.

## Run the agent

The checked-in configurations use `kamalv_agent` and `openai/gpt-5.6-luna`.
Override both together from the command line when testing another harness or
model. Supplying `--agent` replaces the YAML agent list in Harbor 0.24.0.

```sh
make swebench-agent

uv run --locked harbor run \
  --config experiments/swebench_verified/development.yaml \
  --agent eval_adapters.local:LocalCliAgent \
  --ak agent=YOUR_AGENT \
  --ak package_path=../590_agents \
  --ak env_file=../590_agents/.env \
  --model openai/YOUR_DEPLOYMENT
```

Use only `development.yaml` while implementing or tuning the harness. Run
`held-out.yaml` after prompts, roles, budgets, and model assignments are frozen.
Keep SWE-bench results separate from the course-task success rate because the two
benchmarks differ substantially in scope and difficulty.

Harbor caches registry tasks and container layers outside this experiment
directory. They should not be committed to the repository.
