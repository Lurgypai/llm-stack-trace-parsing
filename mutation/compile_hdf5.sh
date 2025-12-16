#!/bin/bash

pushd target_libraries > /dev/null

ROOT_DIR=$(pwd)

rm -r $ROOT_DIR/hdf5-ins

pushd hdf5 > /dev/null
rm -r out
mkdir out
pushd out > /dev/null
cmake .. \
    -DCMAKE_INSTALL_PREFIX=$ROOT_DIR/hdf5-ins \
    -DHDF5_TEST_API_INSTALL=On
make -j`nproc` && make install
popd > /dev/null
popd > /dev/null

popd > /dev/null
