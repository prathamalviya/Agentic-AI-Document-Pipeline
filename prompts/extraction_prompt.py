EXTRACTION_PROMPT = """
Extract structured information from the document.

Return ONLY valid JSON.

Extract:

- Names
- Emails
- Phone Numbers
- Organizations
- Dates
- Skills
- Addresses

Document:

{context}
"""