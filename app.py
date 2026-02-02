import streamlit as st
from code_reviewer import CodeReviewer
import re
from datetime import datetime

st.set_page_config(page_title="AI Code Reviewer", layout="wide")

# --- Session State Initialization ---
if "reviews" not in st.session_state:
    st.session_state.reviews = []
if "selected_review_index" not in st.session_state:
    st.session_state.selected_review_index = None

# --- Helper Functions ---
def start_new_review():
    st.session_state.selected_review_index = None
    st.session_state.code_editor = ""
    st.session_state.description_editor = ""

def load_review(index):
    st.session_state.selected_review_index = index
    # Update the text areas state directly
    st.session_state.code_editor = st.session_state.reviews[index]['code']
    st.session_state.description_editor = st.session_state.reviews[index].get('description', '')

# --- Sidebar: Review History ---
st.sidebar.title("Review History")

if st.sidebar.button("➕ New Review", use_container_width=True):
    start_new_review()
    st.rerun()

st.sidebar.markdown("---")

# Display history (Newest first)
for i, review in enumerate(reversed(st.session_state.reviews)):
    # Calculate actual index in the list
    original_idx = len(st.session_state.reviews) - 1 - i
    
    # Label: Time - Function Name
    label = f"{review['timestamp']} - {review['func_name']}"
    
    # Button style (Primary if selected)
    type_ = "primary" if original_idx == st.session_state.selected_review_index else "secondary"
    
    if st.sidebar.button(label, key=f"hist_{original_idx}", use_container_width=True, type=type_):
        load_review(original_idx)
        st.rerun()

# Clear History Button (at the bottom)
if st.session_state.reviews:
    st.sidebar.markdown("---")
    if st.sidebar.button("🗑️ Clear History", key="clear_hist", use_container_width=True):
        st.session_state.reviews = []
        start_new_review()
        st.rerun()

# --- Main Content ---
st.title("🤖 AI Code Reviewer")
st.write("Paste your Python function below for a senior-level review")

# Code Input
code_input = st.text_area(
    "Your Python Function:",
    height=300,
    placeholder="def my_function(param):\n    '''Describe what your function does'''\n    pass",
    key="code_editor"
)

# Description Input
description_input = st.text_area(
    "Function Description / Intent (Optional):",
    height=100,
    placeholder="e.g. This function should return None for empty input. The docstring might be outdated.",
    key="description_editor",
    help="Provide details about what the code is supposed to do. This overrides the docstring."
)

if st.button("🔍 Review My Code", type="primary"):
    if code_input.strip():
        with st.spinner("Claude is reviewing your code..."):
            try:
                # Perform Review
                reviewer = CodeReviewer()
                # Pass both code and description
                review_result = reviewer.review_code(code_input, description_input)
                
                # Metadata extraction
                timestamp = datetime.now().strftime("%H:%M")
                match = re.search(r"def\s+([a-zA-Z_][a-zA-Z0-9_]*)", code_input)
                func_name = match.group(1) if match else "Snippet"
                
                # Save to history
                new_review = {
                    'timestamp': timestamp,
                    'func_name': func_name,
                    'code': code_input,
                    'description': description_input,
                    'result': review_result
                }
                st.session_state.reviews.append(new_review)
                
                # Select the new review
                st.session_state.selected_review_index = len(st.session_state.reviews) - 1
                st.rerun()
                
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
    else:
        st.warning("Please paste some code to review!")

# --- Display Results ---
if st.session_state.selected_review_index is not None:
    # Get current review data
    review_data = st.session_state.reviews[st.session_state.selected_review_index]
    
    st.divider()
    st.subheader(f"Review for `{review_data['func_name']}`")
    
    # Show description if present
    if review_data.get('description'):
        st.info(f"**Context provided:** {review_data['description']}")
    
    st.markdown(review_data['result'])
    
    # Download
    st.download_button(
        label="📥 Download Review",
        data=review_data['result'],
        file_name=f"review_{review_data['func_name']}_{review_data['timestamp']}.md",
        mime="text/markdown"
    )
