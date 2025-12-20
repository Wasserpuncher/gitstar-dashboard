# Contributing to GitStar Dashboard

Thank you for your interest in contributing to GitStar Dashboard! 🎉

## Code of Conduct

Please be respectful toward other contributors.

## How to contribute

### 1. Report Bugs
- Open a GitHub issue
- Describe the problem in detail
- Provide reproduction steps
- Share your system info (Python version, OS)

### 2. Feature Requests
- Open a discussion on GitHub
- Explain the use case
- Describe the expected functionality

### 3. Code Contributions
1. Fork the repository
2. Create a feature branch: `git checkout -b feature/awesome-feature`
3. Commit your changes: `git commit -m 'Add awesome feature'`
4. Push to the branch: `git push origin feature/awesome-feature`
5. Open a pull request

## Development Setup

```bash
# Clone repository
git clone https://github.com/Wasserpuncher/gitstar-dashboard.git
cd gitstar-dashboard

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -e ".[dev]"
```

## Code Standards

- Python 3.8+ compatible
- Use type hints
- Docstrings for functions
- Follow PEP 8

## Testing

```bash
# Run tests
pytest

# Run with coverage
pytest --cov=gitstar
```

## Command Guidelines

- Use Typer for CLI commands
- Use Rich for output formatting
- Keep commands consistent
- Good help text is important

## Ideas for Contributions

- [ ] Write tests
- [ ] Improve documentation
- [ ] Add new commands
- [ ] Performance optimizations
- [ ] Bug fixes
- [ ] Better error handling
- [ ] More API functionality

## Questions?

- Open an issue or discussion
- Contact us via GitHub

---

Thank you for your support! 🙏
