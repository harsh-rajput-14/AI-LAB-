from itertools import combinations

def negate_literal(literal: str) -> str:
    if literal.startswith('~'):
        return literal[1:]
    return f"~{literal}"

def resolve(clause1: frozenset, clause2: frozenset) -> set:
    resolvents = set()
    for literal in clause1:
        neg_lit = negate_literal(literal)
        if neg_lit in clause2:
            new_clause = (clause1 - {literal}) | (clause2 - {neg_lit})
            resolvents.add(frozenset(new_clause))
    return resolvents

def pl_resolution(kb: list[set[str]], query: str) -> bool:
    clauses = {frozenset(clause) for clause in kb}
    
    negated_query = frozenset({negate_literal(query)})
    clauses.add(negated_query)
    
    print(f"Initial Clauses (including negated query {set(negated_query)}):")
    for c in clauses:
        print(f"  {set(c) if c else 'EMPTY'}")
    print("-" * 40)

    new_clauses = set()
    step = 1

    while True:
        pairs = list(combinations(clauses, 2))
        
        for (c1, c2) in pairs:
            resolvents = resolve(c1, c2)
            
            for res in resolvents:
                if res not in clauses and res not in new_clauses:
                    print(f"Step {step}: Resolved {set(c1)} and {set(c2)}  ==>  {set(res) if res else 'EMPTY CLAUSE (Contradiction!)'}")
                    step += 1
                
                if len(res) == 0:
                    return True
                
                new_clauses.add(res)
        
        if new_clauses.issubset(clauses):
            return False
        
        clauses.update(new_clauses)

if __name__ == "__main__":
    knowledge_base = [
        {'~R', 'W'},
        {'~S', 'W'},
        {'~W', 'Slip'},
        {'R'}
    ]

    query = 'Slip'

    print(f"Attempting to prove: '{query}'\n")
    is_proven = pl_resolution(knowledge_base, query)
    
    print("-" * 40)
    print(f"Result: Query '{query}' is {'PROVEN (True)' if is_proven else 'NOT PROVEN (False)'}.")
