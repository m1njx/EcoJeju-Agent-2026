#!/bin/zsh
cd -- "$(dirname -- "$0")"
exec python3 -I -S launch_product.py "$@"
