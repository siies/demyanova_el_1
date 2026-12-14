#!/bin/bash

LC_ALL=C ls -lQ -- "${1:-/etc}" | grep -iE '^[l-][^"]*"[^"]*\.conf'
