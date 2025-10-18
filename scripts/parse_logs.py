import re
import pandas as pd

# Read the raw log file
with open("../data/raw/server_logs.txt","r") as file:
	logs = file.readlines()

# Regex patter to parse logs
pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}),\d{3} (\w+)(.+)"
data = []

for line in logs:
	matched = re.match(pattern,line)
	if matched:
		timestamp, level, message = matched.groups()
		data.append({"timestamp":timestamp,"level":level,"message":message})

# Convert to Dataframe
df = pd.DataFrame(data)

# Save cleaned CSV
df.to_csv("../data/processed/cleaned_logs.csv",index = False)

print("Success! Log file parsed and save to data/processed/cleaned_logs.csv")
