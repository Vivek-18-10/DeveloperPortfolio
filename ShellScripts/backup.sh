#!/usr/bin/env bash

# Create a compressed archive of one directory in the user's home folder.
set -euo pipefail

if [[ $# -ne 1 ]]; then
  printf 'Usage: %s <source-directory>\n' "$0" >&2
  exit 1
fi

source_dir="$1"
if [[ ! -d "$source_dir" ]]; then
  printf 'Error: source directory does not exist: %s\n' "$source_dir" >&2
  exit 1
fi

source_path="$(cd -- "$source_dir" && pwd -P)"
backup_dir="$HOME/DeveloperPortfolio_Backups"

if [[ "$source_path" == "$backup_dir" || "$source_path" == "$backup_dir/"* ]]; then
  printf 'Error: source directory cannot be inside the backup directory.\n' >&2
  exit 1
fi

mkdir -p -- "$backup_dir"

timestamp="$(date '+%Y%m%d_%H%M%S')"
source_name="$(basename -- "$source_path")"
source_parent="$(dirname -- "$source_path")"
archive_name="${source_name}_${timestamp}.tar.gz"
archive_path="$backup_dir/$archive_name"
log_path="$backup_dir/backup.log"

tar -czf "$archive_path" -C "$source_parent" -- "$source_name"
archive_size="$(du -h -- "$archive_path" | awk '{ print $1 }')"
log_time="$(date '+%Y-%m-%d %H:%M:%S %Z')"
printf '%s | %s | %s\n' "$log_time" "$archive_name" "$archive_size" >> "$log_path"

printf 'Backup created: %s\n' "$archive_name"
printf 'Backup size: %s\n' "$archive_size"
printf 'Backup folder: %s\n' "$backup_dir"
printf 'Log updated: %s\n' "$log_path"
