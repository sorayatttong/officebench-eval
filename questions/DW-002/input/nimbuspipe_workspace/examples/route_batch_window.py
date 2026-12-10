from nimbuspipe.routing.batch_route import route_batch


def submit_window(payloads):
    return route_batch(payloads, group="window", mode="auto")
