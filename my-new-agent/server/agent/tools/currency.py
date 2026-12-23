import httpx
from pydantic import BaseModel, Field

from agent.tools.tool import Tool


class CurrencyArgs(BaseModel):
    amount: float = Field(gt=0, description="Amount of money to convert (must be > 0)")
    from_currency: str = Field(
        min_length=3,
        max_length=3,
        description="3-letter source currency code, e.g. 'USD', 'EUR', 'GBP', 'PKR'",
    )
    to_currency: str = Field(
        min_length=3,
        max_length=3,
        description="3-letter target currency code, e.g. 'PKR', 'USD', 'EUR', 'AED'",
    )


def convert_currency(args: CurrencyArgs) -> str:
    src = args.from_currency.upper()
    dst = args.to_currency.upper()

    try:
        response = httpx.get(f"https://open.er-api.com/v6/latest/{src}", timeout=10)
        response.raise_for_status()
        payload = response.json()
    except httpx.HTTPError as error:
        return f"Currency lookup failed: {error}"

    if payload.get("result") != "success":
        return f"Unsupported source currency: {src}"

    rate = payload.get("rates", {}).get(dst)
    if rate is None:
        return f"Unsupported target currency: {dst}"

    converted = args.amount * rate
    return f"{args.amount:,.2f} {src} = {converted:,.2f} {dst} (1 {src} = {rate:.4f} {dst})"


currency_tool = Tool(
    name="convert_currency",
    description="Convert an amount from one currency to another using live exchange rates",
    args=CurrencyArgs,
    execute=convert_currency,
)
