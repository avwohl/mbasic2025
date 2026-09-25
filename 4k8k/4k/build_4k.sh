#!/bin/bash
# Build 4K BASIC 4.0 from source
#
# Usage: ./build_4k.sh [--regenerate]
#   --regenerate: Force regeneration of disassembly from binary
#
# This script:
# 1. Disassembles the original binary (if needed or --regenerate)
# 2. Applies fixes for overlapping instructions
# 3. Assembles and links to produce the binary
# 4. Verifies the output matches the original

set -e
cd "$(dirname "$0")"

echo "=== Building 4K BASIC 4.0 ==="

# Step 3: Assemble
# Note: Using 4kbas40_new.mac (fixed disassembly) as it builds correctly.
# 4kbas40.mac has improved labels/comments but structural differences that
# prevent exact binary matching.
echo "Assembling..."
python3 -m um80.um80 4kbas40_new.mac -o 4kbas40.rel

# Step 4: Link
echo "Linking..."
python3 -m um80.ul80 4kbas40.rel -o 4kbas40_built.bin -p 0

# Step 5: Verify
# ul80 pads its output with zeros to a whole 128-byte CP/M record (as
# LINK-80 writes whole records), and 4kbas40.bin is 3833 bytes, so
# compare only the length of the original.  (Not cmp -n: the macOS cmp
# reports EOF on the shorter file even within the -n limit.)
echo "Verifying..."
size=$(wc -c < 4kbas40.bin | tr -d ' ')
if head -c "$size" 4kbas40_built.bin | cmp -s 4kbas40.bin -; then
    echo "SUCCESS: Output matches original binary!"
    ls -la 4kbas40.bin 4kbas40_built.bin
    rm -f 4kbas40_built.bin  # Clean up
else
    echo "ERROR: Output differs from original!"
    echo "First difference:"
    head -c "$size" 4kbas40_built.bin | cmp 4kbas40.bin -
    exit 1
fi
