from extract.arbeitnow import fetch_arbeitnow_jobs, save_to_json

if __name__ == "__main__":
    extracted_data = fetch_arbeitnow_jobs()
    save_to_json(extracted_data, "arbeitnow")
