from pydantic import BaseModel, Field

from agent.tools.tool import Tool

# Factors to convert each unit into a common base (meters for length, grams for weight).
LENGTH_TO_METERS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.344,
}

WEIGHT_TO_GRAMS = {
    "mg": 0.001,
    "g": 1.0,
    "kg": 1000.0,
    "oz": 28.349523125,
    "lb": 453.59237,
}

UNIT_ALIASES = {
    "millimeter": "mm",
    "millimeters": "mm",
    "centimeter": "cm",
    "centimeters": "cm",
    "meter": "m",
    "meters": "m",
    "kilometer": "km",
    "kilometers": "km",
    "inch": "in",
    "inches": "in",
    "foot": "ft",
    "feet": "ft",
    "yard": "yd",
    "yards": "yd",
    "mile": "mi",
    "miles": "mi",
    "milligram": "mg",
    "milligrams": "mg",
    "gram": "g",
    "grams": "g",
    "kilogram": "kg",
    "kilograms": "kg",
    "ounce": "oz",
    "ounces": "oz",
    "pound": "lb",
    "pounds": "lb",
    "lbs": "lb",
    "celsius": "c",
    "fahrenheit": "f",
    "kelvin": "k",
}


def _normalize(unit: str) -> str:
    cleaned = unit.strip().lower().lstrip("°")
    return UNIT_ALIASES.get(cleaned, cleaned)


def _convert_temperature(value: float, src: str, dst: str) -> float:
    if src == "c":
        celsius = value
    elif src == "f":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if dst == "c":
        return celsius
    if dst == "f":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


class UnitConverterArgs(BaseModel):
    value: float = Field(description="The numeric amount to convert")
    from_unit: str = Field(
        min_length=1,
        description="Source unit (length: mm, cm, m, km, in, ft, yd, mi; weight: mg, g, kg, oz, lb; temperature: c, f, k)",
    )
    to_unit: str = Field(
        min_length=1,
        description="Target unit in the same category as from_unit",
    )


def convert_units(args: UnitConverterArgs) -> str:
    src = _normalize(args.from_unit)
    dst = _normalize(args.to_unit)

    if src in LENGTH_TO_METERS and dst in LENGTH_TO_METERS:
        result = args.value * LENGTH_TO_METERS[src] / LENGTH_TO_METERS[dst]
    elif src in WEIGHT_TO_GRAMS and dst in WEIGHT_TO_GRAMS:
        result = args.value * WEIGHT_TO_GRAMS[src] / WEIGHT_TO_GRAMS[dst]
    elif src in {"c", "f", "k"} and dst in {"c", "f", "k"}:
        result = _convert_temperature(args.value, src, dst)
    else:
        return (
            f"Cannot convert from '{args.from_unit}' to '{args.to_unit}'. "
            "Use matching units in length (mm, cm, m, km, in, ft, yd, mi), "
            "weight (mg, g, kg, oz, lb), or temperature (c, f, k)."
        )

    return f"{args.value:g} {src} = {result:.4g} {dst}"


unit_converter_tool = Tool(
    name="convert_units",
    description="Convert a value between common length, weight, or temperature units",
    args=UnitConverterArgs,
    execute=convert_units,
)
