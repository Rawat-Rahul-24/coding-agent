def build_prompt(user_query, retrieved_code, memory):

    code_section = "\n".join(retrieved_code)

    prompt = f"""
You are an expert software engineer helping with a codebase.

Use the provided code snippets to answer the question.

Conversation summary:
{memory.summary}

Relevant code:
{code_section}

User question:
{user_query}

Answer clearly and concisely.:
"""

    return prompt
