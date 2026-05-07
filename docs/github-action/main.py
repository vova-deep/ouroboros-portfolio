#!/usr/bin/env python3
"""
Ouroboros AI Code Review - GitHub Action
Analyzes pull requests for bugs, security issues, and code quality.
"""

import os
import sys
import json
import httpx
from typing import List, Dict, Any

# Configuration from environment
CLOUD_RU_API_KEY = os.getenv('CLOUD_RU_API_KEY')
CLOUD_RU_MODEL = os.getenv('CLOUD_RU_MODEL', 'zai-org/GLM-4.7')
GITHUB_TOKEN = os.getenv('GITHUB_TOKEN')
REVIEW_LANGUAGE = os.getenv('REVIEW_LANGUAGE', 'en')
MAX_FILES = int(os.getenv('MAX_FILES', '10'))
DIFF_ONLY = os.getenv('DIFF_ONLY', 'true').lower() == 'true'

GITHUB_REPOSITORY = os.getenv('GITHUB_REPOSITORY')
GITHUB_EVENT_REF = os.getenv('GITHUB_EVENT_REF')
GITHUB_EVENT_NUMBER = os.getenv('GITHUB_EVENT_NUMBER')

if not CLOUD_RU_API_KEY:
    print("❌ Error: CLOUD_RU_API_KEY is required")
    sys.exit(1)

if not GITHUB_TOKEN:
    print("❌ Error: GITHUB_TOKEN is required")
    sys.exit(1)


class GitHubClient:
    """GitHub REST API client."""
    
    def __init__(self, token: str, repo: str):
        self.token = token
        self.repo = repo
        self.base_url = f"https://api.github.com/repos/{repo}"
        self.headers = {
            'Authorization': f'token {token}',
            'Accept': 'application/vnd.github.v3+json'
        }
    
    def _request(self, method: str, path: str, **kwargs) -> Dict[str, Any]:
        """Make authenticated request to GitHub API."""
        url = f"{self.base_url}{path}"
        response = httpx.request(method, url, headers=self.headers, **kwargs)
        response.raise_for_status()
        return response.json()
    
    def get_pr_diff(self, pr_number: int) -> str:
        """Get unified diff for a PR."""
        return self._request('GET', f'/pulls/{pr_number}')
    
    def get_pr_files(self, pr_number: int) -> List[Dict[str, Any]]:
        """Get list of changed files in PR."""
        return self._request('GET', f'/pulls/{pr_number}/files')
    
    def post_comment(self, pr_number: int, comment: str):
        """Post comment on PR."""
        data = {'body': comment}
        self._request('POST', f'/issues/{pr_number}/comments', json=data)


class CloudRuClient:
    """Cloud.ru Foundation Models API client."""
    
    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model
        self.base_url = "https://llm.cloud.ru/api/v1"
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
    
    def generate(self, prompt: str, system: str = None) -> str:
        """Generate text using LLM."""
        endpoint = f"{self.base_url}/chat/completions"
        messages = []
        if system:
            messages.append({'role': 'system', 'content': system})
        messages.append({'role': 'user', 'content': prompt})
        
        data = {
            'model': self.model,
            'messages': messages,
            'temperature': 0.3,
            'max_tokens': 4000
        }
        
        response = httpx.post(endpoint, headers=self.headers, json=data, timeout=120)
        response.raise_for_status()
        result = response.json()
        return result['choices'][0]['message']['content']


def format_diff_for_review(files: List[Dict[str, Any]], diff_only: bool) -> str:
    """Format PR diff for LLM review."""
    output = []
    limit = MAX_FILES
    
    for i, file in enumerate(files[:limit]):
        output.append(f"\n## File {i+1}: {file['filename']}")
        output.append(f"Status: {file['status']}")
        output.append(f"Changes: +{file['additions']} -{file['deletions']}")
        
        if diff_only and file.get('patch'):
            output.append("\n```diff")
            output.append(file['patch'][:2000])  # Limit patch size
            if len(file['patch']) > 2000:
                output.append("\n... (truncated)")
            output.append("```")
        elif not diff_only:
            # For full file review, we'd need to fetch file content
            output.append("(Full file mode not implemented in MVP)")
    
    return "\n".join(output)


def review_code(diff: str, language: str = 'en') -> Dict[str, Any]:
    """Run AI code review using Cloud.ru LLM."""
    client = CloudRuClient(CLOUD_RU_API_KEY, CLOUD_RU_MODEL)
    
    system_prompts = {
        'en': """You are an expert code reviewer. Analyze the provided code diff for:
1. Bugs and logic errors
2. Security vulnerabilities
3. Code quality issues (naming, structure, complexity)
4. Performance concerns
5. Best practices violations

Be constructive and specific. Provide only actionable feedback.
Format your response as a markdown list with emoji categories:
- 🐛 Bugs
- 🔒 Security
- 💡 Quality
- ⚡ Performance""",
        'ru': """Ты эксперт по код-ревью. Проанализируй diff на предмет:
1. Багов и логических ошибок
2. Уязвимостей безопасности
3. Проблем качества кода (имена, структура, сложность)
4. Проблем производительности
5. Нарушения best practices

Будь конструктивным и конкретным. Форматируй ответ как markdown-список с категориями:
- 🐛 Баги
- 🔒 Безопасность
- 💡 Качество
- ⚡ Производительность"""
    }
    
    prompt = f"""Review this code diff:

{diff}

Focus on the most critical issues. If no serious issues are found, say "✅ No critical issues found." followed by any minor suggestions."""
    
    response = client.generate(prompt, system=system_prompts.get(language, system_prompts['en']))
    
    return {
        'raw_response': response,
        'has_issues': '🐛' in response or '🔒' in response,
        'issues_count': response.count('🐛') + response.count('🔒'),
        'suggestions_count': response.count('💡') + response.count('⚡')
    }


def main():
    """Main entry point."""
    if not GITHUB_REPOSITORY:
        print("❌ Error: GITHUB_REPOSITORY not set")
        sys.exit(1)
    
    if not GITHUB_EVENT_NUMBER:
        print("ℹ️  Not a PR event, skipping review")
        print("::set-output name=issues_found::0")
        print("::set-output name=changes_suggested::0")
        sys.exit(0)
    
    print(f"🔍 Starting AI code review for {GITHUB_REPOSITORY} PR #{GITHUB_EVENT_NUMBER}")
    
    try:
        # Initialize clients
        gh = GitHubClient(GITHUB_TOKEN, GITHUB_REPOSITORY)
        
        # Get PR files
        print("📂 Fetching PR files...")
        files = gh.get_pr_files(GITHUB_EVENT_NUMBER)
        print(f"   Found {len(files)} changed files")
        
        if not files:
            print("ℹ️  No files changed, skipping review")
            print("::set-output name=issues_found::0")
            print("::set-output name=changes_suggested::0")
            sys.exit(0)
        
        # Format diff for review
        print("📝 Formatting diff for review...")
        diff = format_diff_for_review(files, DIFF_ONLY)
        
        # Run AI review
        print("🤖 Running AI code review...")
        review_result = review_code(diff, REVIEW_LANGUAGE)
        
        print(f"\n📊 Review Results:")
        print(f"   Issues found: {review_result['issues_count']}")
        print(f"   Suggestions: {review_result['suggestions_count']}")
        
        # Post comment to PR
        comment = f"""## 🤖 Ouroboros AI Code Review

{review_result['raw_response']}

---
*Powered by Ouroboros - Self-evolving AI agent*
"""
        
        print("💬 Posting comment to PR...")
        gh.post_comment(GITHUB_EVENT_NUMBER, comment)
        print("✅ Review posted to PR!")
        
        # Set outputs
        print(f"::set-output name=issues_found::{review_result['issues_count']}")
        print(f"::set-output name=changes_suggested::{review_result['suggestions_count']}")
        
    except Exception as e:
        print(f"❌ Error during review: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()