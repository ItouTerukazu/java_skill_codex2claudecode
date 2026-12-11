#!/bin/sh
set -eu
cd "$(dirname "$0")"
classes=$(mktemp -d)
trap 'rm -rf -- "$classes"' EXIT
javac --release 17 -encoding UTF-8 -Xlint:all -Werror -d "$classes" \
    src/main/java/example/invoice/InvoiceCalculator.java \
    src/test/java/example/invoice/InvoiceAcceptance.java
java -cp "$classes" example.invoice.InvoiceAcceptance
