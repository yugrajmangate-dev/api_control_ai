"""Works out simple sums typed into the chat, without running them as Python code."""
import ast
import operator

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Pow: operator.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}
MAX_LENGTH = 100
MAX_VALUE = 1e15
MAX_POWER = 50


def calculate(expression):
    """Return the result, or raise ValueError if it is not a small sum."""
    if len(expression) > MAX_LENGTH:
        raise ValueError("Expression is too long")
    try:
        return _value(ast.parse(expression.strip(), mode="eval").body)
    except (SyntaxError, ZeroDivisionError, OverflowError) as error:
        raise ValueError("Not a valid sum") from error


def _value(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        result = node.value
    elif isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        result = OPERATORS[type(node.op)](_value(node.operand))
    elif isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left, right = _value(node.left), _value(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > MAX_POWER:
            raise ValueError("Power is too large")
        result = OPERATORS[type(node.op)](left, right)
    else:
        raise ValueError("Not a valid sum")
    if isinstance(result, complex) or abs(result) > MAX_VALUE:
        raise ValueError("Number is too large")
    return result
