import argparse
import turtle


def koch_curve(order: int, length: float) -> None:
    if order == 0:
        turtle.forward(length)
        return
    segment = length / 3
    koch_curve(order - 1, segment)
    turtle.left(60)
    koch_curve(order - 1, segment)
    turtle.right(120)
    koch_curve(order - 1, segment)
    turtle.left(60)
    koch_curve(order - 1, segment)


def draw_snowflake(order: int, length: float) -> None:
    for _ in range(3):
        koch_curve(order, length)
        turtle.right(120)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Draw Koch snowflake with recursion.")
    parser.add_argument("level", type=int, help="Recursion level (0 or more)")
    parser.add_argument("--length", type=float, default=300, help="Side length")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.level < 0:
        raise ValueError("Recursion level must be 0 or more.")

    turtle.speed("fastest")
    turtle.penup()
    turtle.goto(-args.length / 2, args.length / 3)
    turtle.pendown()
    draw_snowflake(args.level, args.length)
    turtle.done()


if __name__ == "__main__":
    main()
