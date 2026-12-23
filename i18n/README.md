# Multilingual Documentation Policy

This repository is intended to make Pangola knowledge accessible across human languages.

## Source and translation model
- Thai (`th`) is the source language for the current Thai cultivation and trading guide.
- English (`en`) is the first international reference translation.
- Additional languages use BCP 47 language tags (for example `lo`, `km`, `vi`, `zh-Hans`, `ar`, `es`, `fr`, `pt`, `hi`, `id`).
- The goal is broad language coverage, not a claim that every language has already been translated.
- Every translation must link to its source and carry a translation status and last-reviewed date.

## Required rules
1. Preserve the meaning, cautions, tables, formulas, citations, and uncertainty of the source.
2. Never silently change numerical values, units, scientific names, or experimental conditions.
3. Localize explanatory language, examples, date/number formatting, and terminology where useful; do not localize historical evidence into a false current fact.
4. Keep original source references and add local references only when independently verified.
5. Mark machine-assisted translations as `needs-review` until checked by a fluent speaker or subject-matter reviewer.
6. If a term has no reliable equivalent, retain the original term and explain it.
7. Do not publish claims about food safety, animal nutrition, fertilizer recommendations, or industrial products without appropriate evidence.
8. New research must be added to the Thai source knowledge base and translated into the maintained language editions.

## Directory convention
- `research/`: Thai source research and synthesis.
- `translations/en/research/`: English edition.
- `translations/<language-tag>/research/`: other language editions.
- `i18n/language-status.md`: coverage and review status.

## Translation status
- `source`: original language content.
- `draft`: translated but not reviewed.
- `needs-review`: requires fluent-language and technical review.
- `reviewed`: language and technical review completed.
- `outdated`: source changed; translation must be synchronized.

## Technical terminology
Maintain consistent terms for fresh matter, dry matter (DM), crude protein (CP), neutral detergent fibre (NDF), acid detergent fibre (ADF), planting material, harvest interval, silage, hay, and dry-matter yield. Define abbreviations at first use in every language.

## Important
“Support all languages” is the repository objective. It does not mean all languages are already translated. The status file must report actual coverage honestly. Community contributions are welcome through pull requests.
