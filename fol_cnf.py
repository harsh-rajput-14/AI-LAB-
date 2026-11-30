import re


def eliminate_implications(expr):
    # Replaces A -> B with (~A | B) and A <-> B with ((~A | B) & (~B | A))
    while "<->" in expr:
        expr = re.sub(r"(\w+\([^)]+\))\s*<->\s*(\w+\([^)]+\))", r"((~\1 | \2) & (~\2 | \1))", expr)
    while "->" in expr:
        expr = re.sub(r"(\w+\([^)]+\))\s*->\s*(\w+\([^)]+\))", r"(~\1 | \2)", expr)
    return expr


def move_negation_inward(expr):
    expr = expr.replace("~~", "")
    # De Morgan's Laws for simple literals
    expr = re.sub(r"~\(([^&|]+)\s*&\s*([^&|]+)\)", r"(~\1 | ~\2)", expr)
    expr = re.sub(r"~\(([^&|]+)\s*\|\s*([^&|]+)\)", r"(~\1 & ~\2)", expr)
    # Quantifier negation
    expr = re.sub(r"~forall\s+(\w+)\s*", r"exists \1 ~", expr)
    expr = re.sub(r"~exists\s+(\w+)\s*", r"forall \1 ~", expr)
    return expr.replace("~~", "")


def skolemize(expr):
    # Replace existential variables with Skolem functions of preceding universal vars
    universal_vars = re.findall(r"forall\s+(\w+)", expr)
    existential_vars = re.findall(r"exists\s+(\w+)", expr)

    for idx, evar in enumerate(existential_vars, 1):
        skolem_term = f"F{idx}({','.join(universal_vars)})" if universal_vars else f"C{idx}"
        expr = re.sub(rf"exists\s+{evar}\s*", "", expr)
        expr = re.sub(rf"\b{evar}\b", skolem_term, expr)
    return expr


def drop_universal_quantifiers(expr):
    return re.sub(r"forall\s+\w+\s*", "", expr).strip()


def fol_to_cnf(fol_expr):
    step1 = eliminate_implications(fol_expr)
    step2 = move_negation_inward(step1)
    step3 = skolemize(step2)
    step4 = drop_universal_quantifiers(step3)
    return step4


if __name__ == "__main__":
    # Example: For all x, Human(x) -> exists y Loves(x, y)
    statement = "forall x Human(x) -> exists y Loves(x, y)"
    print("Original FOL:", statement)
    print("CNF Form:    ", fol_to_cnf(statement))
