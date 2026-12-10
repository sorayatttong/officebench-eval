# Routing API

`nimbuspipe.route_async(payload, *, group=None, mode="auto", priority=None)`
submits an asynchronous route request and returns a ticket string. Most users
import it from the package root:

```python
from nimbuspipe import route_async

ticket = route_async(batch, group="train", mode="auto")
```

The `auto` mode is intended to choose a suitable route path from current request
facts. Some 0.8 prose described this as a direct device path. The current source
layout keeps the user API stable while moving request normalization, queueing,
and backend choice into separate source areas.
