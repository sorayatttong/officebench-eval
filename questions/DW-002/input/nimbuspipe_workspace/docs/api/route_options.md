# Route options

Route options describe the desired group, mode, stream, and priority. `mode` can
be `auto`, `fast`, `host`, or `defer`. Python callers normally pass a few keyword
arguments, and the wrapper fills in defaults before crossing into generated
bindings.

The option names are user-facing. They do not by themselves prove which backend
function is selected for a particular source snapshot.
