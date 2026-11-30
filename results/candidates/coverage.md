# Candidate coverage

## train (5-fold lexicons)

- Gold VMWEs covered exactly: 5355 / 5824 (**91.9%**)
- Candidates: 61251 (positives: 5355)
- By source: {'dep_only': 52011, 'lex_only': 2931, 'both': 6309}
- Positives by source: {'dep_only': 919, 'lex_only': 581, 'both': 3855}
- Coverage by VMWE length: 1 tokens: 0/5, 2 tokens: 5203/5442, 3 tokens: 151/343, 4 tokens: 1/31, 5 tokens: 0/3

## dev

- Gold VMWEs covered exactly: 428 / 466 (**91.8%**)
- Candidates: 5120 (positives: 428)
- By source: {'dep_only': 4308, 'lex_only': 277, 'both': 535}
- Positives by source: {'dep_only': 61, 'lex_only': 41, 'both': 326}
- Coverage by VMWE length: 2 tokens: 413/430, 3 tokens: 15/34, 4 tokens: 0/2
