#!/bin/bash

rm -r target_libraries
mkdir target_libraries

pushd target_libraries > /dev/null

git clone https://github.com/HDFGroup/hdf5.git
git clone https://github.com/Unidata/netcdf-c.git
git clone https://github.com/ornladios/ADIOS2.git

popd > /dev/null

