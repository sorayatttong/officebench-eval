from nimbuspipe import route_async


def main(payload):
    return route_async(payload, group="train", mode="auto")
