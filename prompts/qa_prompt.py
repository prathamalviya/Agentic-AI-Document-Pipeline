QA_PROMPT = """
Answer the user's question using ONLY the document context.

If the answer is not available in the document,
reply:

"The document does not contain this information."

Context:

{context}

Question:

{question}

Answer:
"""