import pandas as pd   
import json           
import glob           
import os

folder_path = r'/Users/annatymoshenko/Desktop/Docs/Data Analysis/Data Set/*.json'
gen_path = '/Users/annatymoshenko/Desktop/Docs/Data Analysis/'

file_list = glob.glob(folder_path)

print(f"Found {len(file_list)} files") #should print "Found 5000 Files, because there is 5000 files in the folder"

all_data = []


# 2. FLATTEN JSON
print(f"Flattening data") 
for file in file_list:
    with open(file, 'r', encoding='utf-8') as json_file: 
        data = json.load(json_file)
        flat_data = pd.json_normalize(data)
        all_data.append(flat_data)

    
# 3. COMBINE MASTER TABLE - combine all 5,000 small tables into one big master table
print(f"Sorting data")  
df = pd.concat(all_data, ignore_index=True)
df_sorted = df.sort_values(by='from_url_id')


df.head(10).to_csv(f'{gen_path}test_export.csv', index=False)

# The columns are named based on the original structure (e.g., scraped_metadata.title) - can select specific columns for the analysis, but I'm going to use all
# clean_df = df[['scraped_metadata.url', 'scraped_metadata.title', 'scraped_metadata.language']]
# clean_df.head()

backlinks_df = df_sorted[['from_url_id', 
                          'webpage_metadata.source_url', 
                          'webpage_metadata.follow_links',
                          'webpage_metadata.nofollow_links',
                          'webpage_metadata.status_code', 
                          'webpage_metadata.language' ]].copy()

print(f"Combining follow and nofollow lists")

# This creates a new column containing one large list of all links
backlinks_df['all_links'] = (
    backlinks_df['webpage_metadata.follow_links'] + 
    backlinks_df['webpage_metadata.nofollow_links']
)

#"Explode" the list so each link in the column "follow_links" and "nofollow_links" gets its own row
print(f"Extracting all backlinks") 
#backlinks_df = backlinks_df.explode('webpage_metadata.follow_links')

#unique_backlinks_df = backlinks_df[['webpage_metadata.follow_links']]
backlinks_df.to_csv(f'{gen_path}all_backlinks.csv', index=False)

#unique_backlinks_df.to_csv('/Users/annatymoshenko/Desktop/Documents/Data Analysis/all_backlinks.csv', index=False)

print(f"Extracted {len(backlinks_df)} total backlinks (follow + nofollow).")
backlinks_df.head()
