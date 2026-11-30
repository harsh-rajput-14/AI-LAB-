def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def occurs_check(var, x, theta):
    if var == x:
        return True
    elif is_variable(x) and x in theta:
        return occurs_check(var, theta[x], theta)
    elif isinstance(x, tuple):
        return any(occurs_check(var, arg, theta) for arg in x)
    return False


def unify_var(var, x, theta):
    if var in theta:
        return unify(theta[var], x, theta)
    elif is_variable(x) and x in theta:
        return unify(var, theta[x], theta)
    elif occurs_check(var, x, theta):
        return None
    else:
        theta[var] = x
        return theta


def unify(x, y, theta=None):
    if theta is None:
        theta = {}
    if theta is None:
        return None
    elif x == y:
        return theta
    elif is_variable(x):
        return unify_var(x, y, theta)
    elif is_variable(y):
        return unify_var(y, x, theta)
    elif isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        if x[0] != y[0]:  # Predicate/Function names must match
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None


if __name__ == "__main__":
    # Represents: Knows(John, x) and Knows(y, Mother(y))
    expr1 = ("Knows", "John", "x")
    expr2 = ("Knows", "y", ("Mother", "y"))

    substitution = unify(expr1, expr2)
    print("MGU (Most General Unifier):", substitution)
