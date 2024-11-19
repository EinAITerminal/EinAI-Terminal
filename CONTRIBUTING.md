# Contributing to EinAI Terminal

## Getting Started

```bash
git clone https://github.com/<org>/einai
cd einai
pip install -e ".[dev]"
```

## Running Tests

```bash
pytest tests/ -v
```

All PRs must pass the full test suite (103+ tests).

## Branch Strategy

- `feature/<name>` — new features
- `hotfix/<name>` — urgent fixes
- `chore/<name>` — maintenance

## Commit Style

```
feat(engine): add NEURAL verdict fast path
fix(analyzer): clamp efficiency score above 0
test(agents): add threat edge cases
```

## Code Standards

- Python 3.10+ type hints required
- No external dependencies beyond `requirements.txt`
- Analyzers must implement `.score()` and `.*_flags()`
- Agents must implement `.score()` and `.*_flags()`
- New patterns must be added to `_NEURAL_PATTERNS` dict

## Adding a New Neural Pattern

1. Add lambda to `_NEURAL_PATTERNS` in `einai/analyzers/neural_analyzer.py`
2. Write a test in `tests/test_analyzers.py`
3. Update `test_10_patterns` count assertion

## Pull Request Checklist

- [ ] Tests pass locally
- [ ] No reduction in test count
- [ ] Follows existing code patterns
- [ ] Conventional Commits format

## Questions

Open an issue.
