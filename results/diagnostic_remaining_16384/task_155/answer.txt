import re

def check_scenario(scenario: str, liar_count: set, statements: dict, days_of_week: set) -> bool:
    def evaluate_statement(stmt: str, speaker: str, sc: str):
        stmt_clean = re.sub(r'[^\w\s]', '', stmt.lower().strip())
        
        if 'i am guilty' in stmt_clean:
            return speaker == sc
        
        match = re.search(r'(\w+)\s+is\s+not\s+guilty', stmt_clean)
        if match:
            accused = match.group(1)
            return accused != sc
            
        return None

    for speaker, stmts in statements.items():
        is_liar = speaker in liar_count
        
        for stmt in stmts:
            val = evaluate_statement(stmt, speaker, scenario)
            
            if val is None:
                continue
            
            expected_truth = not is_liar
            
            if val != expected_truth:
                return False
                
    return True