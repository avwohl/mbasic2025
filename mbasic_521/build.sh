#!/bin/bash
set -euo pipefail

dir=$(dirname "$0")
modules=(bintrp f4 biptrg biedit biprtu bio bimisc bistrs binlin fiveo dskcom dcpm fivdsk init)

build_um80() {
    local module out="$dir/out" objects=()
    mkdir -p "$out"
    for module in "${modules[@]}"; do
        python3 -m um80.um80 "$dir/mbasic_src/$module.mac" -o "$out/$module.rel"
        objects+=("$out/$module.rel")
    done
    image="$out/mbasic_go.com"
    python3 -m um80.ul80 -o "$image" -s "${objects[@]}"
}

run_cpm() {
    local program=$1 command=$2 output=$3 success=$4
    local log="${output%.*}.log"
    # CP/M can return success after an error. Check the report and the new file.
    rm -f "$output"
    if ! CPM_PROGRAM="$program" "$CPMEMU" "$dir/m80.cfg" "$command" </dev/null >"$log" 2>&1 ||
       ! grep -Fq "$success" "$log" || grep -Eq '^[?%]|Undefined Global' "$log" ||
       [[ ! -s "$output" ]]; then
        echo "Build failed. See $log." >&2
        head -n 25 "$log" >&2
        exit 1
    fi
}

build_m80() {
    : "${M80_COM:?Set M80_COM to the path of M80.COM.}"
    : "${L80_COM:?Set L80_COM to the path of L80.COM.}"
    local tool module out="$dir/out/m80"
    for tool in "$M80_COM" "$L80_COM"; do
        if [[ ! -f "$tool" || ! -r "$tool" ]]; then
            echo "Cannot read $tool." >&2
            exit 1
        fi
    done
    if [[ -z ${CPMEMU:-} ]]; then
        CPMEMU=$(command -v cpmemu) || CPMEMU="$dir/../../cpmemu/src/cpmemu"
    fi
    if ! command -v "$CPMEMU" >/dev/null; then
        echo "Set CPMEMU to the path of the cpmemu executable." >&2
        exit 1
    fi

    export MBASIC_DIR="$dir"
    mkdir -p "$out"
    for module in "${modules[@]}"; do
        echo "M80 $module.mac"
        run_cpm "$M80_COM" "$module,$module=B:$module" "$out/$module.rel" 'No Fatal error(s)'
    done

    # With /D:6000, L80 3.44 writes zeros in the DS ranges. See docs/building.md.
    local IFS=,
    echo "L80 mbasic.com"
    image="$out/mbasic.com"
    run_cpm "$L80_COM" "MBASIC/N/Y,/P:100,/D:6000,${modules[*]},/E" "$image" 'Bytes Free'
}

if [[ $# == 0 ]]; then
    build_um80
elif [[ $# == 1 && $1 == --m80 ]]; then
    build_m80
else
    echo "Usage: $0 [--m80]" >&2
    exit 2
fi

cmp "$dir/com/mbasic.com" "$image"
echo "$image matches com/mbasic.com byte for byte."
