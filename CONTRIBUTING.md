# Contributing to AWS Bedrock Document Extractor

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

This project adheres to a code of conduct. By participating, you are expected to uphold this code. Please report unacceptable behavior to the project maintainers.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Screenshots** (if applicable)
- **Environment details** (AWS region, Terraform version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description**
- **Use case and motivation**
- **Proposed solution**
- **Alternative solutions considered**

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Make your changes**
4. **Test thoroughly**
5. **Commit with clear messages** (`git commit -m 'Add amazing feature'`)
6. **Push to your fork** (`git push origin feature/amazing-feature`)
7. **Open a Pull Request**

## Development Setup

### Prerequisites

```bash
# Install dependencies
pip install -r lambda/requirements.txt
pip install -r requirements-dev.txt

# Configure AWS CLI
aws configure --profile your-profile
```

### Local Testing

```bash
# Test Lambda function locally
cd lambda
python -m pytest tests/

# Test Terraform configuration
cd terraform
terraform validate
terraform plan
```

### Code Style

- **Python**: Follow PEP 8
- **Terraform**: Use `terraform fmt`
- **JavaScript**: Use ES6+ standards
- **Comments**: Write clear, concise comments

### Testing Guidelines

- Write unit tests for new features
- Ensure all tests pass before submitting PR
- Maintain or improve code coverage
- Test with different document types

## Project Structure

```
generic-doc-extractor/
├── lambda/              # Lambda function code
│   ├── handler.py      # Main handler
│   ├── config.py       # Configuration
│   └── tests/          # Unit tests
├── terraform/          # Infrastructure code
│   ├── main.tf        # Main configuration
│   ├── variables.tf   # Variables
│   └── outputs.tf     # Outputs
├── web/               # Frontend code
│   ├── app.html      # HTML
│   ├── app.js        # JavaScript
│   └── styles.css    # CSS
├── examples/          # Usage examples
└── docs/             # Documentation
```

## Commit Message Guidelines

Use conventional commits format:

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples

```
feat(lambda): add support for multi-page PDFs

Implement logic to process multi-page PDF documents
by splitting them into individual pages before extraction.

Closes #123
```

```
fix(api): resolve CORS issue with OPTIONS requests

Add proper CORS headers to OPTIONS endpoint to fix
preflight request failures in browsers.

Fixes #456
```

## Documentation

- Update README.md for user-facing changes
- Update ARCHITECTURE.md for architectural changes
- Add inline code comments for complex logic
- Update API documentation for endpoint changes

## Testing Checklist

Before submitting a PR, ensure:

- [ ] All unit tests pass
- [ ] New features have tests
- [ ] Documentation is updated
- [ ] Code follows style guidelines
- [ ] Terraform validates successfully
- [ ] Manual testing completed
- [ ] No sensitive data in commits

## Review Process

1. **Automated checks** run on PR creation
2. **Maintainer review** within 48 hours
3. **Address feedback** and update PR
4. **Approval** from at least one maintainer
5. **Merge** to main branch

## Release Process

1. Update version in relevant files
2. Update CHANGELOG.md
3. Create release tag
4. Deploy to production
5. Announce release

## Questions?

- **GitHub Issues**: For bugs and features
- **GitHub Discussions**: For questions and ideas
- **Email**: Contact maintainers directly

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing! 🎉
