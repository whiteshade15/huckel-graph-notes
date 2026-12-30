#!/bin/bash
# Refait les calculs. Il faut g++, python3, et : pip install networkx ortools highspy
set -e; cd "$(dirname "$0")"
python3 dodeca_preuve.py; python3 dodeca.py; python3 dodeca_tous.py; python3 controle.py
python3 unswappable.py; python3 verif_c60.py; bash c60_bas.sh
