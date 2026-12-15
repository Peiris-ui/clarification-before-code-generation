import re

def check_scenario(scenario: str, liar_count: set, statements: dict, days_of_week: set) -> bool:
    """
    Evaluates the consistency of a scenario where one participant is the criminal based on the given statements.

    This function takes a potential criminal's name (scenario) and a set of liars (liar_count) and checks if
    the statements made by all participants are consistent with this scenario, disregarding any statements
    about the day of the week.

    Parameters:
    - scenario (str): The name of the participant being tested as the potential criminal.
    - liar_count (set): A set of names of participants who are assumed to be liars.
    - statements (dict): A dictionary mapping participant names to lists of their respective statements.
    - days_of_week (set): A set of strings representing the days of the week.

    Returns:
    - bool: True if the scenario is consistent with the statements, False otherwise.

    Test Cases:
    >>> check_scenario("ALICE", {"BOB", "CHARLIE"}, {"ALICE": ["I am guilty."], "BOB": ["ALICE is not guilty."], "CHARLIE": []}, {"MONDAY", "TUESDAY"})
    True
    """
    
    def evaluate_statement_truth(statement: str, speaker: str) -> bool:
        if not days_of_week:
            cleaned_statement = statement
        else:
            day_pattern = '|'.join(re.escape(day) for day in days_of_week)
            cleaned_statement = re.sub(f'({day_pattern})', '', statement, flags=re.IGNORECASE)
        
        if not cleaned_statement.strip():
            return True
            
        # Check for "I am guilty"
        if re.search(r'I\s+am\s+guilty', cleaned_statement, re.IGNORECASE):
            is_true = (speaker == scenario)
        # Check for "{Name} is not guilty"
        elif re.search(r'(\w+)\s+is\s+not\s+guilty', cleaned_statement, re.IGNORECASE):
            name_match = re.search(r'(\w+)\s+is\s+not\s+guilty', cleaned_statement)
            accused_name = name_match.group(1)
            is_true = (accused_name != scenario)
        # Check for "{Name} is guilty"
        elif re.search(r'(\w+)\s+is\s+guilty', cleaned_statement, re.IGNORECASE):
            name_match = re.search(r'(\w+)\s+is\s+guilty', cleaned_statement)
            accused_name = name_match.group(1)
            is_true = (accused_name == scenario)
        # Check for "I am not guilty"
        elif re.search(r'I\s+am\s+not\s+guilty', cleaned_statement, re.IGNORECASE):
            is_true = (speaker != scenario)
        else:
            return True
            
        return is_true

    for speaker, stmt_list in statements.items():
        if not stmt_list:
            continue
        
        is_liar = speaker in liar_count
        
        for statement in stmt_list:
            statement_truth = evaluate_statement_truth(statement, speaker)
            
            if is_liar:
                # Liar must tell a lie (statement must be False)
                if statement_truth:
                    return False
            else:
                # Truth-teller must tell the truth (statement must be True)
                if not statement_truth:
                    return False
                    
    return True