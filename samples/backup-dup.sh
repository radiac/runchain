#!/bin/bash
# Back up ~/backup to B2 using duplicity
set -e

# Secrets
B2_KEY_ID="your-key-id"
B2_APP_KEY="your-application-key"
B2_BUCKET="your-bucket-name"

# Env
LOCAL_ROOT="~/backup/"

# Build bucket URL
B2_URL="b2://$B2_KEY_ID:$B2_APP_KEY@$B2_BUCKET"

# Clear out anything older than 90 days
duplicity remove-older-than 90D -v9 --force $B2_URL

# Perform the backup
#
# * Take a full backup of files every 30D, incremental in between
# * Resolve synlinks to back up the files themselves
# * To exclude files in ~/backup, add: --exclude  '**/.git'
#
# For more options see https://duplicity.gitlab.io/stable/duplicity.1.html
/usr/bin/duplicity \
    --verbosity 1 \
    --full-if-older-than 30D \
    --copy-links \
    --exclude-device-files \
    $LOCAL_ROOT \
    $B2_URL
