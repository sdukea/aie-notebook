from prompt_patterns import PROMPT_PATTERNS

# define the function
def build_prompt(pattern_name, variables, system_override=None):
    pattern = PROMPT_PATTERNS.get(pattern_name)
    if not pattern:
        raise ValueError(
            f"Unknown pattern: {pattern_name}. Available: {list(PROMPT_PATTERNS.keys())}"
        )