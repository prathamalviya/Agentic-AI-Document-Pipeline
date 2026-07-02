from agents.rag_agent import RAGAgent

class RetrievalAgent:
    def __init__(self):
        self.rag = RAGAgent()

    def retrieve_context(self, query):
        results = self.rag.retrieve(query)
        documents = results["documents"][0]
        return "\n".join(documents)