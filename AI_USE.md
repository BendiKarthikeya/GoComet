# AI use

## Tools

I used OpenAI Codex (GPT-5 family) as a coding and analysis partner. It inspected the brief and grader, implemented the Python harness, checked invoice arithmetic, reviewed the unlabeled exam evidence, and helped draft the design notes. The submitted runtime itself uses Anthropic Claude Sonnet through the provided API environment for document-semantic auditing.

## How you worked with them

I asked Codex to implement the assignment end to end, not merely maximize the public score. I checked its work against `GLOSSARY.md`, the report schema, grader source, and raw documents. Deterministic checks verified all exam citations and totals. The model initially treated the autonomous USD 5,000 threshold as item-local; an adversarial eval idea exposed that the rule is invoice-aggregate, so the final code enforces grouping independently of the model.

## Written without AI

No material source file was written entirely without AI assistance. I remained responsible for choosing the architecture, reviewing evidence and arithmetic, and deciding what limitations to disclose.

## Prompt log

The initiating prompt was: “Dear Candidate … Full Stack AI Intern … Assignment Link … so we need to do it.” Codex then inspected the linked public repository, cloned it, read the glossary, schema, examples, answers, and grader, and proposed a semantic rather than layout-specific harness. Follow-up working prompts were implicit tool-directed requests to inspect contracts/invoices, validate calculations, implement persistent extraction, render the scan, create the evidence-grounded report, and run repository validators. No secrets were supplied. The local environment reported `ANTHROPIC_API_KEY=missing`, so Codex did not call Claude or fabricate a practice score.
