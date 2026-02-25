ROLES = {

    "GenAI Engineer": {
        "Python": {"critical": True, "weight": 5},
        "ML Fundamentals": {"critical": True, "weight": 4},
        "LLMs": {"critical": True, "weight": 5},
        "RAG": {"critical": True, "weight": 5},
        "Model Evaluation": {"critical": True, "weight": 4},
        "Prompting": {"critical": False, "weight": 3},
        "MLOps": {"critical": False, "weight": 2},
    },

    "Agentic AI Engineer": {
        "Python": {"critical": True, "weight": 5},
        "LLMs": {"critical": True, "weight": 5},
        "RAG": {"critical": True, "weight": 4},
        "Tool Usage": {"critical": True, "weight": 5},
        "Planning / Reasoning": {"critical": True, "weight": 4},
        "Memory Systems": {"critical": False, "weight": 3},
        "Evaluation": {"critical": False, "weight": 3},
    },

    "Data Scientist": {
        "Python": {"critical": True, "weight": 5},
        "Statistics": {"critical": True, "weight": 5},
        "ML Fundamentals": {"critical": True, "weight": 5},
        "Data Preprocessing": {"critical": True, "weight": 4},
        "Model Evaluation": {"critical": True, "weight": 4},
        "SQL": {"critical": False, "weight": 3},
        "Visualization": {"critical": False, "weight": 2},
    },

    "Data Engineer": {
        "Python": {"critical": True, "weight": 4},
        "SQL": {"critical": True, "weight": 5},
        "Data Warehousing": {"critical": True, "weight": 5},
        "ETL Pipelines": {"critical": True, "weight": 5},
        "Distributed Systems": {"critical": True, "weight": 4},
        "Cloud": {"critical": False, "weight": 3},
        "Orchestration": {"critical": False, "weight": 3},
    },

    "Python Developer": {
        "Python": {"critical": True, "weight": 5},
        "Data Structures": {"critical": True, "weight": 4},
        "OOP": {"critical": True, "weight": 4},
        "Error Handling": {"critical": True, "weight": 3},
        "APIs": {"critical": False, "weight": 3},
        "Testing": {"critical": False, "weight": 2},
        "Performance": {"critical": False, "weight": 2},
    },
}