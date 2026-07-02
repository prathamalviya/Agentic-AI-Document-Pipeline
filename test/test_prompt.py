from agents.prompt_manager import PromptManager
pm = PromptManager()

context = """
John is a Data Scientist.
He knows Python and SQL.
"""

prompt = pm.get_prompt(
    task="summarization",
    context=context
)
print(prompt)