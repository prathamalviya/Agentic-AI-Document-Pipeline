from agents.routing_agent import RoutingAgent

router = RoutingAgent()
queries = [
    "Summarize this document",
    "Extract all skills",
    "What is the salary policy?",
    "Hello AI"
]

for q in queries:
    task = router.detect_task(q)
    model = router.select_model(task)

    print("--------------------")
    print("Query :", q)
    print("Task  :", task)
    print("Model :", model)