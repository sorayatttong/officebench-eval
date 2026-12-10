# NimbusPipe

NimbusPipe is a small open-source-style communication library snapshot used in
examples for message routing and collectives. The repository includes Python
wrappers, checked-in generated binding files, C++ headers, runtime source,
CUDA-style implementation files, documents, examples, tests, and maintenance
notes.

The source tree is meant to be read as text. Building the extension, running GPU
code, contacting services, or generating files is not required to understand how
public APIs are wired in this snapshot.

For public API names, start from the package exports. For implementation claims,
compare the generated binding files with the C++ binding table and runtime
source. Documents describe the project vocabulary, but source files in the same
snapshot are the stronger evidence for current behavior.
