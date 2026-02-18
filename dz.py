events = [
    {"user": "alice", "action": "login"},
    {"user": "bob", "action": "login"},
    {"user": "alice", "action": "logout"},
    {"user": "alice", "action": "login"},
    {"user": "alice", "action": "login"}
]


def collect_stats(events: list):
    stat = {}
    for event in events:
        if event["user"] not in stat:
            stat[event["user"]] = {event.get("action"): 1}
        else:
            if event["action"] not in stat[event["user"]]:
                stat[event["user"]][event.get("action")] = 1
            else:
                stat[event["user"]][event.get("action")] += 1
    return stat




print(collect_stats(events))