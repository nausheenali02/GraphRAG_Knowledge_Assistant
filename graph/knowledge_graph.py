
import networkx as nx


def build_knowledge_graph():
    graph = nx.Graph()

    # Add entities
    entities = [
        ("Artificial Intelligence", "Technology"),
        ("Machine Learning", "Technology"),
        ("Deep Learning", "Technology"),
        ("Natural Language Processing", "Technology"),
        ("Neural Networks", "Technology"),
        ("ChatGPT", "AI Application"),
        ("Gemini", "AI Application"),
        ("OpenAI", "Company"),
        ("Google", "Company"),
        ("Computer Vision", "Technology"),
    ]

    for name, category in entities:
        graph.add_node(name, category=category)

    # Add relationships
    relationships = [
        ("Artificial Intelligence", "Machine Learning", "includes"),
        ("Machine Learning", "Deep Learning", "includes"),
        ("Deep Learning", "Neural Networks", "uses"),
        ("Artificial Intelligence", "Natural Language Processing", "includes"),
        ("Artificial Intelligence", "Computer Vision", "includes"),
        ("OpenAI", "ChatGPT", "developed"),
        ("Google", "Gemini", "developed"),
        ("ChatGPT", "Natural Language Processing", "uses"),
        ("Gemini", "Natural Language Processing", "uses"),
        ("Deep Learning", "Natural Language Processing", "supports"),
    ]

    for source, target, relation in relationships:
        graph.add_edge(source, target, relation=relation)

    return graph


def retrieve_context(graph, question):
    """
    Retrieve graph entities and their connected relationships
    based on keywords in the question.
    """

    question = question.lower()
    matched_nodes = []

    # Find entities mentioned in the question
    for node in graph.nodes:
        if node.lower() in question:
            matched_nodes.append(node)

    # If no direct match, use relevant AI technology nodes
    if not matched_nodes:
        keywords = {
            "ai": "Artificial Intelligence",
            "learning": "Machine Learning",
            "language": "Natural Language Processing",
            "vision": "Computer Vision",
            "neural": "Neural Networks",
        }

        for keyword, entity in keywords.items():
            if keyword in question:
                matched_nodes.append(entity)

    # Include related graph information
    context = []

    for node in matched_nodes:
        context.append(
            f"Entity: {node} "
            f"(Category: {graph.nodes[node]['category']})"
        )

        for neighbor in graph.neighbors(node):
            relation = graph[node][neighbor]["relation"]

            context.append(
                f"{node} --[{relation}]--> {neighbor}"
            )

    if not context:
        return "No directly matching information was found in the knowledge graph."

    return "\n".join(context)
