# Contributing to OpenController API

Thank you for your interest in contributing! 🎉

## Code of Conduct

Be respectful, inclusive, and constructive.

## How to Contribute

### 1. Report Bugs

Open an issue with:
- Clear description
- Steps to reproduce
- Expected vs actual behavior
- Environment details

### 2. Suggest Features

Open an issue with:
- Use case
- Why it's valuable
- Proposed implementation (optional)

### 3. Submit Code

**Fork & Create Branch**

``` bash
git clone https://github.com/YOUR_USERNAME/opencontroller-api.git
cd opencontroller-api
git checkout -b feature/your-feature-name
```

**Setup Environment**

``` bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

**Make Changes**
- Write clear, documented code
- Add tests for new features
- Follow existing style

**Test**

``` bash
pytest
black src/ --check
flake8 src/
```

**Commit**

``` bash
git commit -m "feat: add amazing feature"
```

Commit prefixes:
- feat: New feature
- fix: Bug fix
- docs: Documentation
- refactor: Code refactoring
- test: Add tests
- chore: Maintenance

**Push & PR**

``` bash
git push origin feature/your-feature-name
```

## Development Guidelines

### Code Style
- Python: Follow PEP 8
- Formatting: Use black
- Type hints: Required
- Docstrings: Google style

### Testing
- Write tests for all features
- Maintain >80% coverage
- Test edge cases

### Database Migrations

``` bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## Questions?

Open a Discussion on GitHub.

Thank you for contributing! 🎮