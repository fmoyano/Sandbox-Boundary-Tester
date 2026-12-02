#!/bin/sh
set -e
cd "$(dirname "$0")/build"
exec ctest -j1 --output-on-failure "$@"
