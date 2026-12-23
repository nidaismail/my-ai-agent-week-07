import secrets
import string

from pydantic import BaseModel, Field

from agent.tools.tool import Tool

SYMBOLS = "!@#$%^&*-_=+?"


class PasswordArgs(BaseModel):
    length: int = Field(
        default=16,
        ge=6,
        le=128,
        description="Desired password length between 6 and 128 characters (default 16)",
    )
    include_symbols: bool = Field(
        default=True,
        description="Whether to include special symbols like !@#$%^&* (default true)",
    )


def generate_password(args: PasswordArgs) -> str:
    required = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
    ]
    alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits
    if args.include_symbols:
        required.append(secrets.choice(SYMBOLS))
        alphabet += SYMBOLS

    remaining = [secrets.choice(alphabet) for _ in range(args.length - len(required))]
    chars = required + remaining
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


password_tool = Tool(
    name="generate_password",
    description="Generate a cryptographically secure random password with customizable length and symbols",
    args=PasswordArgs,
    execute=generate_password,
)
