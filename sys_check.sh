#!/bin/bash

# ---- Date & Time ----
echo "Date & Time: $(date)" > log.txt

# ---- Disk usage ----
echo "" >> log.txt
echo "Disk Usage:" >> log.txt
df -h >> log.txt

# ---- Logged in user ----
echo "" >> log.txt
echo "Current User: $(whoami)" >> log.txt


# ---- Directory check ----
if [ ! -d "deploy_app" ]; then
    mkdir deploy_app
    echo "deploy_app directory created"
fi

# ---- Move log file ----
mv log.txt deploy_app/

echo "System check completed. Log moved to deploy_app/"
