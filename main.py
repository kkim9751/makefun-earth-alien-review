"""make.fun entry: Earth, Reviewed by a Polite Alien.

Prints the one-line entry for the bounty
https://make.fun/bounty/u-bryanphan-earth-reviewed-by-a-polite-alien-c9e253e3
"""

# The alien's verdict: five stars, and one star.
# The oceans and snacks earned the five.
FIVE = "Five stars for the oceans and the snacks"
ONE = "one star because the locals keep staring at the sky and calling it a simulation"

LINE = f"{FIVE}; {ONE}."


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
