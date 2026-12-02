#!/bin/sh
set -e
cd "$(dirname "$0")/build"
exec ./sbt "$@"
