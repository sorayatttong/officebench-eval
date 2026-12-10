# Status and tickets

Route APIs return ticket strings so callers can log or poll work later. A ticket
identifies a submitted route request; it is not the transferred payload and does
not prove that device work has already completed.

Status helpers use the route binding family but are separate from the submit
entry point.
