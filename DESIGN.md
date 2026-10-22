# Design

## Fact model

Ingestion stores one immutable record per email or attachment, keyed by canonical mailbox reference (`batch/email#attachment`). Each record has received-at UTC, media kind, SHA-256, and grader-compatible text by page. Scan pages additionally have rendered PNGs. This is deliberately lossless: the model sees the whole as-of mailbox, so a duplicate, amendment, credit, or ledger line cannot disappear behind retrieval. Every output fact points back to exact document, page, and quote.

## Conflicts

The audit prompt encodes an authority lattice: signed instruments, authorized category-specific notices and feedback, operational records, other correspondence, then quoted/untrusted text. Effective and pickup dates are mandatory. Stronger sources win; equally applicable amendment and authorized rate notice remain a conflict when the contract explicitly leaves them unranked. Conflict items contain both sources and a low/high overcharge range. A named but absent necessary instrument produces `cannot_determine`, never a guessed rate.

## Confidence

Confidence means the probability that both verdict and amount are right. The model lowers it for scan/OCR extraction, incomplete corroboration, weaker authority, date ambiguity, and disagreement; deterministic code clamps it to [0,1]. Clean, cross-checked contract/invoice/tracking calculations should be near 0.95, while OCR-only or abstention cases are lower. The next calibration step is reliability bins and Brier/AUROC measurement over held-out eval mailboxes; I would then replace prompt-only estimates with a calibrated mapping of explicit evidence features.

## People in the loop

Supervised mode can run internal alerts/reminders but only drafts disputes, claims, and document requests. Conflicts escalate. Autonomous execution requires complete authoritative evidence, no relevant conflict, a reversible remedy, a Schedule 1 recipient, reliable pickup evidence, and outbound value below USD 5,000. A deterministic postprocessor enforces the threshold across all outbound findings on the same invoice, preventing a split dispute from bypassing it. Irreversible acceptance, renewal, payment, or settlement is never generated.

## Feedback

The complete feedback envelope is stored with world, batch, decision time, fact, scope, and item ID. Re-ingestion is idempotent. The model is told to require every standing `applies_to` filter and its validity dates; one-off approval, reject, close, and override affect only the named key. Later signed evidence still outranks feedback where the glossary says it should. Feedback-changed outputs carry `learned_at`, preserving an audit trail.

## New documents

Every report reconstructs the truth from all documents received by `as_of`; it does not append stale conclusions. Recent same-mode reports are included only to identify changed keys. A changed finding keeps a stable ID and lists it in `supersedes`; a newly discovered historical issue from a backdated document is marked `retro`. Expired alerts and paid risks naturally disappear. New layouts need no regex because the semantic pass consumes grader-normalized pages and scan images.

## Cost

The exam mailbox contains 86 extracted documents and about 114k characters. One call therefore uses roughly 30k input tokens plus output. At that density, 1,000 documents are about 350k input tokens, but batches repeatedly include accumulated history, so actual cost depends on batch count and provider pricing. Ingestion is local and fast; observed extraction was under one second for the exam mailbox. A production design would cache contract interpretations and audit only affected invoice clusters, then run a cheaper evidence verifier.

## What I'd do next

First I would run the full practice and custom eval suite with the grading Claude key, inspect misses, and calibrate confidence. Next I would split extraction, candidate generation, calculation, and citation verification into explicit typed stages; retry invalid citations automatically; and add property tests for half-up rounding, FX conversion, window boundaries, feedback scope, and aggregate action gating. For scale I would maintain a versioned fact graph and re-audit only keys touched by new documents without sacrificing cross-batch duplicate detection.
