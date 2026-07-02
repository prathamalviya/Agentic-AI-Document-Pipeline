from prompts.summary_prompt import SUMMARY_PROMPT
from prompts.extraction_prompt import EXTRACTION_PROMPT
from prompts.qa_prompt import QA_PROMPT


class PromptManager:
    def get_prompt(
        self,
        task,
        context,
        question=None
    ):

        if task == "summarization":
            return SUMMARY_PROMPT.format(
                context=context
            )

        elif task == "extraction":
            return EXTRACTION_PROMPT.format(
                context=context
            )

        elif task == "qa":
            return QA_PROMPT.format(
                context=context,
                question=question
            )

        else:
            return question