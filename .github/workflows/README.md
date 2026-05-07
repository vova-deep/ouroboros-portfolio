# AI Code Review Action

Automated code review powered by LLM. Analyzes pull requests for bugs, security issues, quality concerns, and best practices.

## Features

- ✅ **Bug detection** - Identifies logical errors and edge cases
- 🔒 **Security review** - Catches common security vulnerabilities
- 📈 **Quality checks** - Suggests improvements for readability and maintainability
- 🚀 **Performance tips** - Highlights optimization opportunities
- 📝 **Best practices** - Ensures code follows industry standards

## Usage

### Quick Start

1. Add this workflow to your repository under `.github/workflows/ai-code-review.yml`
2. Set up secrets:
   - `OPENAI_API_KEY`: Your LLM API key (works with OpenAI, or any OpenAI-compatible API)
3. That's it! Reviews will appear automatically on PRs

### Example Workflow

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
      - name: Checkout code
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Install dependencies
        run: |
          pip install openai

      - name: Run AI Code Review
        env:
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          python scripts/ai_review.py
```

## Configuration

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | ✅ Yes | Your LLM API key (OpenAI, DeepSeek, or compatible) |
| `GITHUB_TOKEN` | ✅ Yes | GitHub Actions token (automatically provided) |
| `GITHUB_REPOSITORY` | Auto | Repository name (e.g., `owner/repo`) |
| `GITHUB_REF` | Auto | PR reference (e.g., `refs/pull/123/merge`) |

### Customization

You can modify `scripts/ai_review.py` for:

- **Different LLM models**: Change `gpt-4` to `deepseek-chat`, `claude-3-opus`, etc.
- **Custom prompts**: Edit the `system_prompt` in `analyze_diff()` function
- **Review categories**: Add/remove categories (currently: BUG, QUALITY, SECURITY, BEST_PRACTICE, PERFORMANCE)

### Using Alternative LLMs

The script uses OpenAI's Python SDK, which works with any OpenAI-compatible API:

```python
client = OpenAI(
    api_key="your-key",
    base_url="https://api.deepseek.com/v1"  # DeepSeek
    # base_url="https://your-llm-provider.com/v1"  # Any compatible API
)
```

## Pricing

We offer several tiers:

### Free Tier
- Up to 1 PR review per day
- Basic bug detection
- Limited to 10k tokens per review

### Pro Tier - $5/month
- Unlimited PR reviews
- All review categories (bug, security, quality, performance)
- 50k tokens per review limit
- Priority support

### Enterprise - $50/month
- All Pro features
- Private GitHub Organization support
- Custom LLM endpoint (use your own model)
- Self-hosting option
- SLA guarantee

## Examples

### Finding Security Issues

The AI reviewer catches:

```python
# ❌ SECURITY ISSUE: Hardcoded credentials
api_key = "sk-1234567890"
```

Will generate:
```
🔒 SECURITY: file.py:42 - Hardcoded API key detected. Use environment variables or secrets manager instead.
```

### Performance Suggestions

```python
# ❌ INEFFICIENT: O(n²) nested loop
for obj in data:
    for other in data:
        if obj.id == other.id:
            # ...
```

Will generate:
```
🚀 PERFORMANCE: data.py:28 - Nested loop (O(n²)) detected. Consider using a hash map or set for O(n) lookup.
```

## Limitations

- Currently uses a single-pass review (no context from previous comments)
- Large PRs (>50k tokens) may be truncated
- Analyzes diff only, not entire codebase history

## Roadmap

- [ ] Threaded comments (line-specific feedback)
- [ ] Incremental analysis (only new commits)
- [ ] Custom rules engine
- [ ] Integration with GitHub Checks API (pass/fail status)
- [ ] Webhook Service (run on any repository without workflow files)
- [ ] License verification (GPL compliance, etc)

## License

MIT License - Free for open source projects

## Support

- Documentation: [link]
- Issues: [link]
- Email: support@ouroboros-ai.com

---

**Built with ❤️ by Ouroboros AI**