#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You (make.fun entry).

Prints exactly one line: the dog's two-star review of its owner.
"""

# Structure: star rating, the owner's own couch rule broken for laptop
# Greg, steak vs. beige pellets, a drizzle-cancelled walk, then the one
# reluctant compliment — the blanket lifted nightly. 195 of 199 chars.
REVIEW = (
    "★★☆☆☆ 'No dogs on the couch,' he said, then gave my cushion to "
    "laptop Greg, ate steak over my beige pellets, and cancelled my "
    "walk for drizzle — yet he lifts the blanket nightly. Would nap again."
)


def main() -> None:
    print(REVIEW)


if __name__ == "__main__":
    main()
