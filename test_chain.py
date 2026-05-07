from chain import load_graph, load_chain

graph = load_graph()
chain = load_chain(graph)

questions = [
    "Who are the authors at ComixCanal?",
    "Which comics belong to the Horror genre?",
    "What is the highest rated comic?",
    "Which author wrote the most comics?",
    "List all comics published by ComixCanal Press",
]

for q in questions:
    print(f"\nQ: {q}")
    result = chain.invoke({"query": q})
    print(f"A: {result['result']}")
    print("-" * 50)