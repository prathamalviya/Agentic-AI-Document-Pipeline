class RoutingAgent:
    def __init__(self):
        pass

    def detect_task(self, user_query: str):
        query = user_query.lower()

        if any(word in query for word in [
            "summary",
            "summarize",
            "brief",
            "overview"
        ]):
            return "summarization"

        elif any(word in query for word in [
            "extract",
            "find",
            "list",
            "identify",
            "json"
        ]):
            return "extraction"

        elif any(word in query for word in [
            "what",
            "who",
            "when",
            "where",
            "why",
            "how"
        ]):
            return "qa"

        else:
            return "general"

    def select_model(self, task):
        if task == "summarization":
            return "mistral"

        elif task == "extraction":
            return "qwen"

        elif task == "qa":
            return "llama"

        else:
            return "llama"