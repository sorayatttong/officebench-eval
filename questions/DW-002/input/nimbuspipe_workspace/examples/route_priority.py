from nimbuspipe import route_async
from nimbuspipe.streams import stream_for_group


def submit_high_priority(payload):
    stream = stream_for_group("train", priority=8)
    return route_async(payload, group="train", priority=8, stream=stream)
