# Project walkthrough: Multi-Framework Control Engineering

## 1. The problem

Security and GRC teams often maintain control descriptions in spreadsheets, policy documents, and separate framework trackers. That creates duplicated work and makes it difficult to answer basic engineering questions:

- Is every control defined consistently?
- Does each control have an accountable owner?
- Is there a test that can assess whether it operates?
- What evidence should support that test?
- Which framework requirements does the control relate to?
- Can a change be checked automatically before it is accepted?

This project explores a practical answer: define controls once in a structured format, validate the structure automatically, and generate useful documentation from the same source.

## 2. The solution in one view

`controls/controls.json` is the source of truth. Each control contains a stable identifier, statement, owner, test procedure, evidence source, and framework mappings.

The JSON Schema in `schemas/control.schema.json` defines the allowed shape and data types. The Python validator checks the control catalogue. Unit tests exercise expected behaviour. The documentation generator creates the control catalogue and framework coverage matrix. GitHub Actions runs these checks whenever changes are pushed or proposed.

The optional FastAPI service provides read-only access to the catalogue. An optional AI helper can suggest test and evidence wording, but those suggestions are advisory and do not replace validation or human judgment.

## 3. What a control record means

A control is more than a sentence saying what an organization should do.

- **ID:** a stable reference used in discussions, tests, and evidence requests.
- **Statement:** the expected security outcome or activity.
- **Owner:** the role accountable for operating the control.
- **Test:** the procedure a reviewer can follow to assess design or operation.
- **Evidence source:** the record or system that could substantiate the test.
- **Framework mappings:** references that help organize cross-framework coverage.

The project contains 25 fictional controls. They are examples for demonstrating the data model and automation workflow, not controls asserted to exist at a real organization.

## 4. Framework mapping without false equivalence

The catalogue maps control themes to ISO/IEC 27001:2022 Annex A, SOC 2, and NIST CSF 2.0. A mapping is a navigational relationship, not proof that one control satisfies every requirement in another framework.

A real implementation would retain the source reference, rationale, scope, reviewer, review date, and mapping confidence. Auditors and control owners would still need to assess whether the control's design, operation, scope, and evidence satisfy the applicable criteria.

## 5. CI quality gate: the successful path

The valid baseline run on the `main` branch completed successfully:

https://github.com/shassanahmed93-rgb/multi-framework-control-engineering/actions/runs/48754017847

The workflow installed dependencies, validated the control catalogue, ran unit tests, and checked that generated documentation was current. This demonstrates that a valid set of control definitions can pass through the automated quality checks.

## 6. CI quality gate: the rejection path

To prove that the validator does more than simply pass, a separate demo branch intentionally changed the `owner` field for `IAM-01` from a string to an integer.

That violates the JSON Schema, which expects an owner value of the correct type. The workflow failed at the schema-validation step. Unit tests and the documentation check were skipped because the earlier validation step failed.

- Failed run: https://github.com/shassanahmed93-rgb/multi-framework-control-engineering/actions/runs/48754220011
- Demonstration pull request: https://github.com/shassanahmed93-rgb/multi-framework-control-engineering/pull/1

The pull request is deliberately left open as evidence. Do not merge it. The defect lives on the demo branch; the valid `main` branch is unchanged.

## 7. How to reproduce locally

Use Python 3.11 or newer:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/validate_controls.py
python -m unittest discover -s tests -v
python scripts/generate_docs.py
```

To reproduce the negative test locally, make a temporary copy of `controls/controls.json`, change one control's `owner` value to a number, and run the validator. It should return a non-zero exit code. Restore the valid file afterwards.

## 8. What this proves, and what it does not

**It demonstrates:**
- structured, machine-readable control definitions;
- schema-based data validation;
- repeatable documentation generation;
- unit-test execution in CI;
- a quality gate that rejects a deliberately malformed control record;
- an initial API and optional AI-assisted suggestion extension point.

**It does not demonstrate:**
- a completed ISO 27001, SOC 2, or NIST audit;
- that any real organization is compliant;
- that the fictional controls are operating effectively;
- collection or verification of real-world evidence;
- production-grade identity, authorization, audit logging, or evidence storage.

## 9. Sensible next engineering steps

For a production-oriented evolution, I would add versioned control releases, mapping provenance and reviewer approval, evidence metadata and integrity checks, authenticated role-based access, immutable audit events, policy-as-code checks, and integrations with cloud, identity, ticketing, and vulnerability systems.

AI suggestions should remain explainable and reviewable. Deterministic validation should remain authoritative, and no AI output should independently declare a control effective or an organization compliant.

## 10. Suggested walkthrough for a reviewer

1. Open `controls/controls.json` and inspect a few control records.
2. Open `schemas/control.schema.json` to see the data contract.
3. Review `docs/CONTROL_CATALOG.md` and `docs/FRAMEWORK_COVERAGE.md`.
4. Open the successful CI run to see the valid baseline pass.
5. Open the negative-test pull request and failed CI run to see malformed input rejected.
6. Read the production improvements section in the README to understand the limitations and next steps.

**Core takeaway:** this project turns a control catalogue from static documentation into structured data that can be validated, tested, and regenerated through an engineering workflow.
