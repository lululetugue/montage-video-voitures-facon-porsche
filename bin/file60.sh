#!/bin/bash
cd /root/le-dossier/bin
printf '%s\n' A/f1 A/f2 A/f3 A/f4 B/f1 B/f2 B/f3 B/f4 | xargs -P 2 -I{} sh -c 'python3 jet.py /root/le-dossier/jobs/2026-12-22-{}.json > /tmp/r_$(echo {}|tr / _).log 2>&1'
echo fini > /tmp/r_fini
