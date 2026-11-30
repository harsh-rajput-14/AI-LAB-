def is_var(term):
    return term[0].islower()


def substitute(theta, atom):
    pred, args = atom
    return (pred, tuple(theta.get(arg, arg) for arg in args))


def unify_atoms(atom1, atom2, theta=None):
    if theta is None:
        theta = {}
    if atom1[0] != atom2[0] or len(atom1[1]) != len(atom2[1]):
        return None
    for a, b in zip(atom1[1], atom2[1]):
        if a == b:
            continue
        elif is_var(a):
            if a in theta and theta[a] != b:
                return None
            theta[a] = b
        elif is_var(b):
            if b in theta and theta[b] != a:
                return None
            theta[b] = a
        else:
            return None
    return theta


def forward_chain(facts, rules, query):
    inferred = set(facts)
    while True:
        new_facts = set()
        for premises, conclusion in rules:
            # Match single or multi-premise rules via substitution chaining
            substitutions = [{}]
            for premise in premises:
                next_subs = []
                for theta in substitutions:
                    sub_premise = substitute(theta, premise)
                    for fact in inferred:
                        new_theta = unify_atoms(sub_premise, fact, dict(theta))
                        if new_theta is not None:
                            next_subs.append(new_theta)
                substitutions = next_subs

            for theta in substitutions:
                derived = substitute(theta, conclusion)
                if derived not in inferred:
                    new_facts.add(derived)
                    if derived == query:
                        return True, inferred | new_facts

        if not new_facts:
            break
        inferred |= new_facts
    return query in inferred, inferred


if __name__ == "__main__":
    # Facts: American(West), Weapon(Missile), Sells(West, Missile, Nono), Hostile(Nono)
    kb_facts = [
        ("American", ("West",)),
        ("Weapon", ("Missile",)),
        ("Sells", ("West", "Missile", "Nono")),
        ("Hostile", ("Nono",)),
    ]

    # Rule: American(x) & Weapon(y) & Sells(x, y, z) & Hostile(z) => Criminal(x)
    kb_rules = [
        (
            [
                ("American", ("x",)),
                ("Weapon", ("y",)),
                ("Sells", ("x", "y", "z")),
                ("Hostile", ("z",)),
            ],
            ("Criminal", ("x",)),
        )
    ]

    goal_query = ("Criminal", ("West",))
    proved, all_facts = forward_chain(kb_facts, kb_rules, goal_query)
    print(f"Query {goal_query} proved? {proved}")
