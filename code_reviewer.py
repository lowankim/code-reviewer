import anthropic
import os
from dotenv import load_dotenv
from prompts import REVIEW_PROMPT_TEMPLATE

class CodeReviewer:
    def __init__(self, model="claude-sonnet-4-20250514", max_tokens=50000):
        load_dotenv()
        api_key = os.getenv('ANTHROPIC_API_KEY')
        self.model = model
        self.max_tokens = max_tokens
        try:
            self.client = anthropic.Anthropic(api_key=api_key)
        except Exception as e:
            print(f"Failed to initialize Anthropic client: {str(e)}")
            exit(1)

    
    def review_code(self, code_to_review, description=""):
        """Send code to Claude for review"""
        
        context_section = ""
        if description:
            context_section = f"User's description of intended behavior (this overrides docstrings):\n{description}"
            
        prompt = REVIEW_PROMPT_TEMPLATE.format(
            code_to_review=code_to_review,
            context_section=context_section
        )
        
        # Check if the prompt length exceeds the maximum allowed length
        if len(prompt) > self.max_tokens:
            print(
                f"Prompt length ({len(prompt)} characters) exceeds maximum "
                f"allowed length ({self.max_tokens} characters)"
            )
            exit(1)
            
        stream = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            messages=[
                {
                    "role": "user", 
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }
            ],
            stream=True
        )
        
        full_response = ""
        for event in stream:
            if event.type == "content_block_delta":
                full_response += event.delta.text
                
        return full_response
    
    def save_report(self, review_result, filename="review_report.md"):
        """Save the review to a file"""
        with open(filename, 'w') as f:
            f.write(review_result)
        print(f"\n✅ Review saved to {filename}")


# Example usage
if __name__ == "__main__":
    reviewer = CodeReviewer()
    
    # Example code to review
    sample_code = '''
def calculate_average(numbers):
    """Calculate the average of a list of numbers"""
    sum = 0
    for i in range(len(numbers)):
        sum = sum + numbers[i]
    return sum / len(numbers)
'''
    
    print("🔍 Reviewing your code...\n")
    review = reviewer.review_code(sample_code, "This function should handle empty lists by returning None.")
    print(review)
    
    # Save to file
    reviewer.save_report(review)