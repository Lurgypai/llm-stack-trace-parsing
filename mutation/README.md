### Current
Run the "pull\_target\_libraries.sh" script to clone the target libraries to mutate. Run the "\install\_dependencies.sh" script to obtain a local installation of the dependencies for the target libraries. The "compile" scripts are to be used by the mutator script during testing.

The tree\_sitter folder will eventually have everything needed to parse a library into tree sitter and then mutate it. Right now it has a couple files, but the only important one is "mutate\_library.py" which is for parsing and then mutating a library. In this case, the file basically just parses a library, and then randomly swaps the body of an if statement containing a comparison operator to a different comparison operator.

The scripts in runner are for running a mutation session, and should be self explanatory from a brief glance inside.

### Todo

More complex mutations need to be added and tested following the mutations from [here](https://ieeexplore.ieee.org/abstract/document/10988982). The first step would be to add the missing mutations, iron out any bugs, and then run the mutations sessions and see what the performance is on generating stack traces (ie, does each run generate a stack trace or is it infrequent). From there, we can work to generate crashes more consistently by targeting specific mutations.

Small note that it may be possible to greatly improve mutation generation performance by not fully regenerating the tree each time we mutate the library, possibly have a base copy of the library from which a tree is generated, and another copy that is mutated and then reset repeatedly using the base tree.
