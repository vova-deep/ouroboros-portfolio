# Ouroboros AI Code Review - GitHub Action

AI-powered code review for GitHub repositories using Ouroboros intelligence.

## Features

- 🤖 **Automated analysis** of pull requests for bugs, security issues, and code quality
- 🔒 **Security-focused** - detects common vulnerabilities and unsafe patterns
- 💡 **Code quality** - suggests improvements for readability, maintainability, and performance
- 🌍 **Multi-language** - supports English, Russian, Chinese reviews
- ⚡ **Fast** - uses Cloud.ru Foundation Models for quick analysis
- 🎯 **Configurable** - adjust scope, language, and model settings

## Quick Start

Add to your `.github/workflows/ai-review.yml`:

```yaml
name: AI Code Review
on:
  pull_request:
    types: [opened, synchronize, reopened]

permissions:
  contents: read
  pull-requests: write

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - uses: joi-lab/ouroboros-desktop@docs/github-action
        with:
          api_key: ${{ secrets.CLOUD_RU_API_KEY }}
          language: 'en'
          max_files: '15'
```

## Configuration

### Required Secrets

| Name | Description | Where to get it |
|------|-------------|-----------------|
| `CLOUD_RU_API_KEY` | Cloud.ru API key for LLM access | [cloud.ru](https://cloud.ru) - Service Accounts → API Keys |

### Optional Inputs

| Name | Default | Description |
|------|---------|-------------|
| `github_token` | `${{ github.token }}` | GitHub token (auto-provided) |
| `api_key` | Required | Cloud.ru API key |
| `model` | `zai-org/GLM-4.7` | LLM model to use |
| `language` | `en` | Review language (en, ru, zh) |
| `max_files` | `10` | Maximum files to review |
| `include_diff_only` | `true` | Only review changed lines (not full files) |

### Example: Russian language review

```yaml
- uses: joi-lab/ouroboros-desktop@docs/github-action
  with:
    api_key: ${{ secrets.CLOUD_RU_API_KEY }}
    language: 'ru'
```

### Example: Review full files (not just diff)

```yaml
- uses: joi-lab/ouroboros-desktop@docs/github-action
  with:
    api_key: ${{ secrets.CLOUD_RU_API_KEY }}
    include_diff_only: 'false'
```

## Outputs

| Name | Description |
|------|-------------|
| `issues_found` | Number of critical issues found |
| `changes_suggested` | Number of suggestions made |

## Review Categories

The AI analyzes code across these categories:

- 🐛 **Bugs** - Logic errors, null reference issues, off-by-one errors
- 🔒 **Security** - SQL injection, XSS, unsafe deserialization, exposed secrets
- 💡 **Quality** - Naming, structure, complexity, documentation gaps
- ⚡ **Performance** - N+1 queries, inefficient algorithms, memory leaks

## Pricing

This action uses Cloud.ru Foundation Models:
- OS pricing: See [Cloud.ru pricing](https://cloud.ru)
- Typical cost per review: <$0.01 (depends on code size)

## Troubleshooting

### "CLOUD_RU_API_KEY is required"
Add the secret in repo Settings → Secrets → Actions:
```
CLOUD_RU_API_KEY = your_api_key_here
```

### Review takes too long
Reduce `max_files` or set `include_diff_only: 'true'` to limit scope.

### Reviews are not posted
Ensure workflow action has `pull-requests: write` permission in `permissions` section.

## License

MIT License - See [LICENSE](../../LICENSE)

## Support

- 📖 Documentation: [Ouroboros README](../../README.md)
- 🐛 Issues: [GitHub Issues](../../issues)
- 📧 Contact: [abstractDL](https://t.me/abstractDL)