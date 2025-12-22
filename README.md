# LLM Stack Trace Parsing for DMLs

The goal of this repository is to provide the tools needed to:
1. Download and compile target DMLs (HDF5, ADIOS, NetCDF)
2. Mutate target libraries using Tree-Sitter
3. Compile and target libraries and run test suites, storing stack traces
4. Fine tune LLM's using stack traces
5. Test LLM base bug prediction via stack trace for DMLs

The two folders contained here are as follows:

### Parsing

Governs LLM based stack traced parsing. For now just contains a basic runner script.

### Mutation

Contains the scripts to download and perform mutation.
