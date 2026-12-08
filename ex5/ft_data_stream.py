import random
from typing import Generator


def gen_event(
    players: list[str], actions: list[str]
) -> Generator[tuple[str, str], None, None]:
    while True:
        random_player = random.choice(players)
        random_action = random.choice(actions)
        yield (random_player, random_action)


players: list[str] = ["hamzh", "saqer", "yamin", "ihsan"]
actions: list[str] = ["run", "swim", "codeing", "grab"]

events = gen_event(players, actions)

print("=== Game Data Stream Processor ===")

for i in range(1000):
    almngl, btmnql = next(events)
    print(f"Event {i}: Player {almngl} did action {btmnql}")

new_list = []

for i in range(1, 11):
    new_list += [next(events)]

print(f"Built list of 10 events: {new_list}")


def consume_event(
    lst: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while len(lst) > 0:
        rand = random.choice(lst)
        selected_event = rand
        new_lst = []
        removed = False

        for i in lst:
            if i == rand and not removed:
                removed = True
                continue

            new_lst += [i]

        lst[:] = new_lst
        yield selected_event


for event in consume_event(new_list):
    print(f"Got event from list: {event}")
    print(f"Remains in list: {new_list}")
