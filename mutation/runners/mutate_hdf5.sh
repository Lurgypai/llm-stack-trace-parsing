#!/bin/bash

# restore
pushd ../target_libraries/hdf5
git reset --hard HEAD
popd

# apply mutation
python3 ../tree_sitter/mutate_library.py

# recompile
pushd ..
echo "Compiling..."
./compile_hdf5.sh > /dev/null
echo "Finished compiling, running tests"
popd

# test
filename=out/$(date +"%Y-%m-%d_%H-%M-%S").log
../target_libraries/hdf5-ins/bin/testhdf5 > $filename 2>&1
../target_libraries/hdf5-ins/bin/h5_api_test >> $filename 2>&1

#cleanup
rm *.h5
