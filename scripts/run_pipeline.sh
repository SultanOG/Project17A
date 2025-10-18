#!/bin/bash

# Define log file path
LOG_FILE=~/Desktop/17A/logs/pipeline_run.log

# Timestamp
START_TIME=$(date +"%Y-%m-%d %H:%M:%S")

echo "------------------------------------" | tee -a "$LOG_FILE"
echo "Pipeline run started at: $START_TIME" | tee -a "$LOG_FILE"

# Run ETL and capture output + errors
if python3 ~/Desktop/17A/scripts/parse_logs.py 2>&1 | tee -a "$LOG_FILE" && \
   python3 ~/Desktop/17A/scripts/load_to_mysql.py 2>&1 | tee -a "$LOG_FILE"; then
    END_TIME=$(date +"%Y-%m-%d %H:%M:%S")
    echo "Pipeline run completed successfully at: $END_TIME" | tee -a "$LOG_FILE"
else
    END_TIME=$(date +"%Y-%m-%d %H:%M:%S")
    echo "Pipeline run failed at: $END_TIME" | tee -a "$LOG_FILE"
fi


echo "------------------------------------" >> $LOG_FILE
echo "" >> $LOG_FILE