# Stream policy

Stream tokens carry a name and priority. Default streams are filled in by Python
option handling, while C++ source observes stream facts when selecting or
executing work.

Stream policy can affect route selection, but stream documentation alone does
not identify the submit path for a public API.
