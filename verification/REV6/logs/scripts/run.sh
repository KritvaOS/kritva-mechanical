#!/bin/bash
# usage: run.sh <logname> <cmd...>  : records command, UTC start/end, exit code, full output
L=<WORK>/logs/$1.log; shift
{ echo "# host: $(uname -srm); $(. /etc/os-release; echo $PRETTY_NAME)"; echo "# cwd: $PWD"; echo "# cmd: $*"; echo "# start: $(date -u +%FT%TZ)"; } > "$L"
"$@" >> "$L" 2>&1; rc=$?
{ echo "# end: $(date -u +%FT%TZ)"; echo "# exit: $rc"; } >> "$L"
echo "$(date -u +%FT%TZ) exit=$rc $(basename $L) :: $*" >> <WORK>/logs/COMMAND_INDEX.txt
tail -${T:-15} "$L"; exit $rc
