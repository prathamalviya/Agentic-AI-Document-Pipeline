# agents/supervisor_agent.py

from agents.routing_agent import RoutingAgent
from agents.retrieval_agent import RetrievalAgent
from agents.prompt_manager import PromptManager
from agents.validation_agent import ValidationAgent
from agents.response_agent import ResponseAgent

from llms.llama import Llama
from llms.mistral import Mistral
from llms.qwen import Qwen


class SupervisorAgent:

    def __init__(self):

        # Initialize all agents
        self.router = RoutingAgent()
        self.retrieval = RetrievalAgent()
        self.prompt_manager = PromptManager()
        self.validator = ValidationAgent()
        self.response = ResponseAgent()

        # Initialize all LLMs
        self.llama = Llama()
        self.mistral = Mistral()
        self.qwen = Qwen()

    def execute(self, question):

        try:
            # Detect User Task
            task = self.router.detect_task(question)
            print(f"\nDetected Task : {task}")

            # Select Best Model
            model = self.router.select_model(task)
            print(f"Selected Model : {model}")

            # Retrieve Context
            context = self.retrieval.retrieve_context(question)
            if not context:
                return self.response.error(
                    "No relevant information found in the document."
                )

            # Generate Prompt
            prompt = self.prompt_manager.get_prompt(
                task=task,
                context=context,
                question=question
            )

            # Call Selected LLM
            if model == "llama":
                answer = self.llama.generate(prompt)

            elif model == "mistral":
                answer = self.mistral.generate(prompt)

            elif model == "qwen":
                answer = self.qwen.generate(prompt)

            else:
                answer = self.llama.generate(prompt)

            # Validate Response
            valid = self.validator.validate(answer)
            if not valid:
                return self.response.error(
                    "LLM response validation failed."
                )

            # Return Final Response
            return self.response.format_response(answer)

        except Exception as e:

            return self.response.error(
                f"Supervisor Error : {str(e)}"
            )