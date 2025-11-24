def check_brackets(expression: str) -> str:
    stack = []

    # Відповідності відкриваючої → закриваючої
    pairs = {
        '(': ')',
        '[': ']',
        '{': '}'
    }

    for char in expression:
        # Якщо відкриваюча дужка — кладемо в стек
        if char in pairs:
            stack.append(char)

        # Якщо закриваюча дужка — перевіряємо відповідність
        elif char in pairs.values():
            if not stack:
                return "Несиметрично — зайва закриваюча дужка"

            last_open = stack.pop()

            if pairs[last_open] != char:
                return f"Несиметрично — невірна пара: {last_open}{char}"

    # Після проходження всього рядка
    if stack:
        return "Несиметрично — зайві відкриваючі дужки"

    return "Симетрично"


# Тести з умови
examples = [
    "( ){[ 1 ]( 1 + 3 )( ){ }}",
    "( 23 ( 2 - 3);",
    "( 11 }"
]

for ex in examples:
    print(f"{ex}: {check_brackets(ex)}")