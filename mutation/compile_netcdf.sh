#!/bin/bash

DEPENDENCY_DIR="$(pwd)/dependencies"

pushd target_libraries > /dev/null

ROOT_DIR=$(pwd)

rm -r $ROOT_DIR/netcdf-ins

pushd netcdf-c > /dev/null
rm -r out
mkdir out
pushd out > /dev/null
cmake .. \
    -DCMAKE_INSTALL_PREFIX=$ROOT_DIR/netcdf-ins \
    -DNETCDF_ENABLE_DAP=Off \
    -DNETCDF_ENABLE_HDF5=On \
    -DNETCDF_ENABLE_TESTS=On \
    -DCMAKE_PREFIX_PATH=$DEPENDENCY_DIR/hdf5-ins/cmake
make -j`nproc` && make install
popd > /dev/null
popd > /dev/null

popd > /dev/null
