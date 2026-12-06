#!/bin/sh
# Fails while any ⟦...⟧ placeholder is left in the published site.
if grep -rn "⟦" src/ ; then echo "FAIL: fill in the placeholders above"; exit 1; fi
echo "OK: no placeholders left"
