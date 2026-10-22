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
    