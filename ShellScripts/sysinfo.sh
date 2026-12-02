#!/usr/bin/env bash

# Show a short system profile for the assignment.
set -euo pipefail

student_name="Vivek Punia"
roll_number="KRMU2668240"

printf 'Student: %s\n' "$student_name"
printf 'Roll number: %s\n' "$roll_number"
printf 'Date: %s\n' "$(date '+%Y-%m-%d %H:%M:%S %Z')"

cpu_model="$(awk -F ': ' '/^model name/ { print $2; exit }' /proc/cpuinfo)"
physical_cores="$(lscpu | awk -F: '
  /^Core\(s\) per socket/ { gsub(/[[:space:]]/, "", $2); cores = $2 }
  /^Socket\(s\)/ { gsub(/[[:space:]]/, "", $2); sockets = $2 }
  END { print cores * sockets }
')"
logical_cpus="$(nproc)"

printf '\nCPU model: %s\n' "$cpu_model"
printf 'Physical CPU cores: %s\n' "$physical_cores"
printf 'Logical CPUs: %s\n' "$logical_cpus"

read -r total_memory used_memory < <(free -h | awk '$1 == "Mem:" { print $2, $3 }')
printf '\nMemory total: %s\n' "$total_memory"
printf 'Memory used: %s\n' "$used_memory"

printf '\nTop 3 processes by CPU usage:\n'
ps -eo pid,comm,%cpu --sort=-%cpu | sed -n '1,4p'
