# Multi-Framework Control Engineering

A small, evidence-oriented control engineering project that defines security controls once as JSON, validates them against JSON Schema, and generates human-readable documentation plus framework coverage reports.

## Role this project targets
**Junior / Associate GRC Engineer, Security Compliance Engineer, or GRC Automation Analyst.**

## Requirement demonstrated
Translate control requirements into reusable machine-readable definitions, map one control library to multiple frameworks, and enforce quality gates in CI so malformed or incomplete control changes cannot merge unnoticed.

## What I built
- 25 fictional security controls with owners, test procedures, evidence sources, status, frequency, and mappings.
- A JSON Schema (Draft 2020-12) that rejects missing fields, invalid identifiers, unknown properties, and malformed framework references.
- A Python validator and documentation generator.
- A read-only FastAPI service for control lookup, filtering, and framework coverage.
- An optional AI-assisted evidence/test suggestion script using an OpenAI-compatible chat completions API. Suggestions are advisory and require human review.
- A GitHub Actions workflow that runs validation, unit tests, and regenerates documentation on pushes and pull requests.
- Generated control catalogue and framework coverage matrix for ISO/IEC 27001:2022 Annex A, SOC 2 Trust Services Criteria, and NIST CSF 2.0.

> **Important:** Framework mappings are illustrative crosswalks for a fictional environment. They are not legal interpretations, audit conclusions, or proof that an organization is compliant. A mapping indicates a relationship to investigate, not equivalence between frameworks.

## Repository layout
```
.
├── .github/workflows/validate-controls.yml
├── api/main.py
├── controls/controls.json
├── docs/
│   ├── CONTROL_CATALOG.md
│   └── FRAMEWORK_COVERAGE.md
├── schemas/control.schema.json
├── scripts/
│   ├── ai_assist.py
│   ├── generate_docs.py
│   └── validate_controls.py
├── tests/test_controls.py
├── requirements.txt
└── README.md
```

## Run locally
Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/validate_controls.py
python -m unittest discover -s tests -v
python scripts/generate_docs.py
uvicorn api.main:app --reload
```

The API exposes `GET /health`, `GET /controls`, `GET /controls/{control_id}`, and `GET /frameworks/coverage`. Filter controls with `GET /controls?framework=SOC_2` or `GET /controls?owner=Security%20Operations`.

### Optional AI-assisted suggestions

Set `OPENAI_API_KEY` and optionally `OPENAI_BASE_URL` / `OPENAI_MODEL`, then run:

```bash
python scripts/ai_assist.py IAM-02
```

The script sends only the selected fictional control definition to the configured model endpoint. Review all generated test steps and evidence suggestions. The tool does not collect evidence, execute tests, or determine compliance.

The generator writes two Markdown files under `docs/`. Re-run it after changing the control library.

## CI behaviour
The workflow runs on pushes and pull requests. It installs dependencies, validates every control against the schema, runs tests, regenerates documentation, and fails if generated documentation is stale. A malformed control therefore fails the check before it can be merged under a required-status-check branch protection policy.

## Verified CI demonstrations

The repository includes two real GitHub Actions runs that demonstrate both sides of the quality gate:

| Scenario | What happened | Evidence |
|---|---|---|
| Valid baseline | Schema validation, unit tests, and generated-documentation check completed successfully on `main`. | [Successful CI run](https://github.com/shassanahmed93-rgb/multi-framework-control-engineering/actions/runs/48754017847) |
| Deliberately invalid change | In a separate demo branch, the `owner` value for `IAM-01` was changed from a string to an integer. JSON Schema validation failed, and later steps were skipped. | [Failed CI run](https://github.com/shassanahmed93-rgb/multi-framework-control-engineering/actions/runs/48754220011) · [Demo pull request #1](https://github.com/shassanahmed93-rgb/multi-framework-control-engineering/pull/1) |

The negative-test pull request is intentionally left open and must **not** be merged. The `main` branch remains on the valid implementation. This is a controlled demonstration of the pipeline rejecting malformed data, not a failure in the current baseline.

For a step-by-step walkthrough, see [the presentation guide](docs/PRESENTATION_GUIDE.md).


## AI-assisted testing and evidence: safe extension point
The structured fields make it possible to add an AI assistant that proposes test cases, evidence requests, and likely gaps. In a production design, AI output should be advisory, cite the source material, preserve human approval, and never mark a control effective or compliant. Deterministic schema validation and test rules remain authoritative.

## What I would do differently in production
1. Version the schema and control library, and publish immutable releases.
2. Add provenance metadata, evidence timestamps, retention rules, and cryptographic hashes for evidence objects.
3. Introduce framework-specific mapping references with source citations and review dates.
4. Add policy-as-code checks, signed attestations, role-based approvals, and audit logging.
5. Store evidence in a controlled system rather than committing sensitive evidence to Git.
6. Add API endpoints and authenticated integrations with ticketing, cloud posture, identity, and vulnerability tools.
7. Add mapping confidence and reviewer sign-off; never infer compliance from a control-to-framework mapping alone.

## What I learned
A control library becomes useful to engineers when it is testable and consistently structured, not merely written in a spreadsheet. JSON Schema catches structural defects early, while Python can enforce cross-record rules and generate repeatable outputs. Framework mapping is the judgment-heavy part: similar control themes do not mean identical scope, intent, or audit evidence. I would therefore treat mappings as reviewed relationships with traceable sources, not automatic compliance claims.

## Data and safety
All control examples are fictional. No customer evidence, credentials, personal data, or third-party systems are included or scanned.

## License
MIT
