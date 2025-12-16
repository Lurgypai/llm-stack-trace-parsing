# clean hdf5 install for netcfd

rm -rf dependencies
mkdir dependencies
pushd dependencies > /dev/null

ROOT_DIR=$(pwd)
git clone https://github.com/HDFGroup/hdf5.git
git switch hdf5_1_16
pushd hdf5 > /dev/null
mkdir out
pushd out > /dev/null
cmake .. \
    -DCMAKE_INSTALL_PREFIX=${ROOT_DIR}/hdf5-ins \
    -DHDF5_ENABLE_ZLIB_SUPPORT=On
make -j`nproc` && make install
popd > /dev/null
popd > /dev/null

popd > /dev/null
