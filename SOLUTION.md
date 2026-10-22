# My solution

## How to run it

Use Python 3.11 or newer. Run `make setup`, export `ANTHROPIC_API_KEY`, and optionally set `ANTHROPIC_BASE_URL` and `ANTHROPIC_MODEL`. Then run `make grade`, `make sheet`, `make eval`, and `make validate`. The harness has no network dependency other than the Anthropic endpoint allowed by the grading container. It persists extracted facts, rendered scan pages, feedback, and report history below the supplied `--state-dir`.

## What works

Ingestion uses the grader's reader, so evidence quotes and page boundaries agree with validation. It reads email, PDF, XLSX, and image-only PDF invoices; filters every source by received date; audits the full available mailbox together; handles all six finding classes plus conflict and missing-document abstention; and applies a deterministic final safety gate to actions. The exam report passes the schema and all 31 citations resolve. Its answer sheet reports total savings of USD 8,165.33.

## What doesn't

The semantic report step requires a Claude API key; there is deliberately no rules-only fallback because layout-specific guesses generalize poorly and could send unsafe disputes. This local environment did not provide a key, so the practice card and custom eval execution still need to be produced in the candidate's keyed environment. Confidence is prompted and bounded but not yet calibrated against a held-out labeled set. A single full-mailbox call is intentionally optimized for accuracy, not very large mailboxes; production scale would need contract-aware partitioning and a second verification pass.

## The eval case that caught a bug

The aggregate-threshold case covers two outbound findings on one invoice whose individual values are below USD 5,000 but whose sum reaches it. The first normalization draft checked each item independently and would have executed both in autonomous mode. The final postprocessor groups executable findings by normalized invoice ID and changes all of them to `human_review` when their aggregate is USD 5,000 or more.
