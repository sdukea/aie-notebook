from prompt_patterns import PROMPT_PATTERNS

# define the function
def build_prompt(pattern_name, variables, system_override=None):
    pattern = PROMPT_PATTERNS.get(pattern_name)
    if not pattern:
        raise ValueError(
            f"Unknown pattern: {pattern_name}. Available: {list(PROMPT_PATTERNS.keys())}"
        )

    # handling missing variables
    missing = [var for var in pattern['variables'] if var not in variables]

    """
    if the chosen prompt pattern needs variables such as 'role', 'experience', 'style', 'priority' and 'task'
    and if you forgot to specify 'task', then missing = ['task']

    - var for var in pattern['variables'] iterates through all the variables for the chosen pattern
    - list comprehension adds the missing variable if 'var' not in variables (input)
    - this is what we'd give for the input 'variables' ('task' is missing):
        variables = {
        "role": "Python tutor",
        "experience": "10 years",
        "style": "simple and direct",
        "priority": "understanding over memorization"
    }
    - inherently, we check the given variables input with the actual variables the prompt needs - to find the missed
    """

    if missing:
        raise ValueError(
            f"Missing variables for {pattern_name}: {missing}"
        )

    # render prompt
    rendered = pattern['template'].format(**variables)

    """
    - **variables automatically unpacks all the given variables and formats it to the pattern template so that the
    rendered prompt is the template filled with the given (input) user variables
    - if variables are missing, this won't get executed as we would have already raised an error above/stops execution
    """

    system = system_override or (
        f"You are an AI assistant applying the {pattern['name']} prompt pattern. "
        "Follow the instructions in the user prompt precisely. "
        "Be clear, accurate, and specific. Avoid unnecessary verbosity, "
        "never invent facts, and explicitly acknowledge uncertainty when needed."
    )

    return {
        "system": system,
        "user": rendered,
        "pattern": pattern_name,
        "metadata": {
            "description": pattern['description'],
            "variables_used": list(variables.keys())
        }
    }

# multi-turn
def build_multi_turn(pattern_name, turns, system_override=None):
    pattern = PROMPT_PATTERNS.get(pattern_name)
    if not pattern:
        raise ValueError(
            f"Unknown pattern: {pattern_name}"
        )

    system = system_override or (
            f"You are an AI assistant applying the {pattern['name']} prompt pattern. "
            "Follow the instructions in the user prompt precisely. "
            "Be clear, accurate, and specific. Avoid unnecessary verbosity, "
            "never invent facts, and explicitly acknowledge uncertainty when needed."
        )

    """
    - how 'turns' will look like:
    turns = [
        ("user", "What is machine learning?"),
        ("assistant", "Machine learning is a field of AI."),
        ("user", "Give me an example.")
    ]
    """

    # initial message – the system prompt
    messages = [{"role": "system", "content": system}]
    for role, content in turns:
        messages.append({"role": role, "content": content})

    return {
        "messages": messages,
        "temperature": pattern['temperature'],
        "pattern": pattern_name
    }

