REVIEW_PROMPT_TEMPLATE = """You are a senior Python developer conducting a code review.

Please review the following Python function:
```python
{code_to_review}
```

{context_section}

Provide a detailed review with:

1. **Overall Assessment**: Brief summary of code quality
2. **Issues Found**: List issues by severity (Critical, Major, Minor)
   - For each issue: explain what's wrong and why it matters
3. **Improved Code**: Provide a refactored version with all fixes
4. **Explanation of Changes**: Describe what you changed and why

Be thorough but constructive. Focus on:
- Correctness vs. docstring/comments
- Performance and efficiency
- Code quality (PEP 8, naming, readability)
- Error handling and edge cases
- Best practices and maintainability
"""
