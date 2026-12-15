from extract.arbeitnow import fetch_arbeitnow_jobs
from extract.jobcy import fetch_jobcy_jobs
from extract.reed import fetch_reed_jobs
from extract.utils import save_to_json

# TODO (end of extraction step):
# Wrap EACH source (fetch + save) in its own try/except here in main.py
# → if one fails: print the error and continue to the next source
# → fetch functions keep raising errors (don't catch them inside)

if __name__ == "__main__":
    #arbeitnow_extracted_data = fetch_arbeitnow_jobs()
    #save_to_json(arbeitnow_extracted_data, "arbeitnow")
    #jobcy_extracted_data = fetch_jobcy_jobs()
    #save_to_json(jobcy_extracted_data, "jobcy")
    reed_extracted_data = fetch_reed_jobs(["data engineer", "software engineer"])
    save_to_json(reed_extracted_data, "reed")
