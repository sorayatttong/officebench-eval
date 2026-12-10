from nimbuspipe.collectives.exchange import exchange_async


def exchange_payload(payload):
    return exchange_async(payload, group="train")
