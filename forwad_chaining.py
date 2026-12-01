from itertools import product

def implies(a: bool, b: bool) -> bool:
    return (not a) or b

def kb_is_true(P: bool, Q: bool, R: bool) -> bool:
    rule1 = implies(P, Q)
    rule2 = implies(Q, R)
    rule3 = P
    return rule1 and rule2 and rule3

def check_entailment():
    symbols = ['P', 'Q', 'R']
    entails = True

    print(f"{'P':<3} {'Q':<3} {'R':<3} | {'KB':<5} | {'Query (R)'}")
    print("-" * 30)

    for values in product([False, True], repeat=len(symbols)):
        P, Q, R = values
        kb_val = kb_is_true(P, Q, R)
        query_val = R

        print(f"{str(P)[0]:<3} {str(Q)[0]:<3} {str(R)[0]:<3} | {str(kb_val):<5} | {str(query_val)[0]}")

        if kb_val and not query_val:
            entails = False

    print("-" * 30)
    print(f"Does KB entail Query? {entails}")

if __name__ == "__main__":
    check_entailment()
