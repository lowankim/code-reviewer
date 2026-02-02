# 🤖 AI Code Reviewer

A Streamlit-based application that uses Anthropic's Claude 3.5 Sonnet to provide senior-level code reviews for Python functions. It offers detailed feedback on correctness, performance, code quality, and best practices.

## Features

- **Instant Code Analysis**: Paste your Python code and get immediate feedback.
- **Context-Aware Reviews**: Provide optional descriptions or intent to override existing docstrings and guide the AI.
- **Interactive History**: View a stack of previous reviews in the sidebar, switch between them, or download reports.
- **Review Categories**:
  - Overall Assessment
  - Critical/Major/Minor Issues
  - Refactored Code with Fixes
  - Detailed Explanations
- **Streaming Responses**: Handles long reviews gracefully with real-time streaming.

## Prerequisites

- Python 3.8+
- An [Anthropic API Key](https://console.anthropic.com/)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/code-reviewer.git
   cd code-reviewer
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory and add your API key:
   ```env
   ANTHROPIC_API_KEY=your_api_key_here
   ```

## Usage

1. **Run the application:**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser:**
   The app usually starts at `http://localhost:8501`.

3. **Review Code:**
   - Paste your Python function into the "Your Python Function" text area.
   - (Optional) Add specific instructions or intent in the "Function Description" box.
   - Click **🔍 Review My Code**.

## Project Structure

```
code-reviewer/
├── app.py                # Main Streamlit application (Frontend)
├── code_reviewer.py      # Core logic for interacting with Anthropic API
├── prompts.py            # AI Prompt templates
├── requirements.txt      # Python dependencies
├── .env                  # Environment variables (not committed)
└── README.md             # Project documentation
```

## Technologies

- **Frontend**: [Streamlit](https://streamlit.io/)
- **AI Model**: Anthropic Claude 3.5 Sonnet
- **SDK**: `anthropic` Python library
- **Environment**: `python-dotenv`

## License

MIT
