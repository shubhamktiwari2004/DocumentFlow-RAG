from app.services.vector_store import delete_all_records

remaining_records = delete_all_records()

print("REMAINING RECORDS:", remaining_records)
