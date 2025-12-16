#!/bin/bash

for i in {1..10}; do
    echo "Iteration $i"
    ./mutate_hdf5.sh
done
