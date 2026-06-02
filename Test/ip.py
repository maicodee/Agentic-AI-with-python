import pandas as pd
import ipaddress

# Excel file name
input_file = "OSM_BULK_IP_UPDATE_SERVICE_REPORT_18052026.xlsx"

# Read Excel file
df = pd.read_excel(input_file)

# Create copy of original data
updated_df = df.copy()

# AF column = index 31
af_column_index = 31

# CI column = index 86
# (C=3 ... CI=87 in Excel, Python starts from 0)
ci_column_index = 86

# Get actual column names
af_column_name = df.columns[af_column_index]
ci_column_name = df.columns[ci_column_index]

# Function to add +1 to IP
def increment_ip(ip):
    try:
        return str(ipaddress.ip_address(str(ip).strip()) + 1)
    except:
        return ip

# Update AF column
updated_df[af_column_name] = updated_df[af_column_name].apply(increment_ip)

# Update CI column
updated_df[ci_column_name] = updated_df[ci_column_name].apply(increment_ip)

# Output file
output_file = "updated_output.xlsx"

# Create Excel with 2 tabs
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

    # Original sheet
    df.to_excel(writer, sheet_name="Original_Data", index=False)

    # Updated sheet
    updated_df.to_excel(writer, sheet_name="Updated_IPs", index=False)

print("AF and CI columns updated successfully!")
print("Updated file created:", output_file)