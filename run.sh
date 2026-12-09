#!/bin/bash

if [[ $# -lt 1 ]]; then
  echo "usage: $(basename $0) YEAR [DAY]"
  exit 1
elif [[ ! -d $1 ]]; then
  echo "year $1 not found"
  exit 1
fi

year=$1
day=$2
[[ -n $day ]] && subdirs=$year/day$day || subdirs=$year/day*

for subdir in $subdirs; do
  echo
  echo " === $year Day ${subdir#*day} ==="
  pushd $subdir >/dev/null
  python3 main.py
  popd >/dev/null
done
