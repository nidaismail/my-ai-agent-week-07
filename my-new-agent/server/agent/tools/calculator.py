import ast
import math
import operator

from pydantic import BaseModel, Field

from agent.tools.tool import Tool

BINARY_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

SAFE_FUNCS = {
    "abs": abs,
    "ceil": math.ceil,
    "cos": math.cos,
    "floor": math.floor,
    "log": math.log,
    "log10": math.log10,
    "pow": pow,
    "round": round,
    "sin": math.sin,
    "sqrt": math.sqrt,
    "tan": math.tan,
}

SAFE_CONSTS = {
    "e": math.e,
    "pi": math.pi,
}


def _eval_node(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.Name) and node.id in SAFE_CONSTS:
        return SAFE_CONSTS[node.id]
    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPS:
        return UNARY_OPS[type(node.op)](_eval_node(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in BINARY_OPS:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 1000:
            raise ValueError("Exponent is too large")
        return BINARY_OPS[type(node.op)](left, right)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        func = SAFE_FUNCS.get(node.func.id)
        if func is None:
            raise ValueError(f"Unsupported function: {node.func.id}")
        call_args = [_eval_node(arg) for arg in node.args]
        return float(func(*call_args))
    raise ValueError("Unsupported syntax in math expression")


class CalculatorArgs(BaseModel):
    expression: str = Field(
        min_length=1,
        description="Math expression to evaluate, e.g. '(25 * 4) + sqrt(144)' or '2 ** 10'",
    )


def calculate(args: CalculatorArgs) -> str:
    try:
        tree = ast.parse(args.expression, mode="eval")
        result = _eval_node(tree)
    except ZeroDivisionError:
        return "Math error: division by zero"
    except (SyntaxError, ValueError, OverflowError) as error:
        return f"Math error: {error}"

    if result.is_integer():
        return str(int(result))
    return f"{result:.6g}"


calculator_tool = Tool(
    name="calculate",
    description=(
        "Safely evaluate an arithmetic or math expression "
        "(supports +, -, *, /, //, %, **, parentheses, pi, e, sqrt, abs, round, sin, cos, tan, log)"
    ),
    args=CalculatorArgs,
    execute=calculate,
)
