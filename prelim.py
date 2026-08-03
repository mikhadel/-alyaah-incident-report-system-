reports = []
report_id_counter = 1

def show_menu():
    print("\n=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
    print("1. Submit a new report")
    print("2. Review all submitted reports")
    print("3. Update report status")
    print("4. Count reports by status")
    print("5. Exit")

def submit_report():
    global report_id_counter
    print("\n=== SUBMIT NEW REPORT ===")
    reporter_name = input("Enter reporter name: ")
    incident_type = input("Enter incident type (lost id / room issue / lab equipment damage / bullying): ")
    priority = input("Enter priority (low / medium / high): ")
    description = input("Enter incident description:\n")
    evidence = input("Is there evidence attached? (yes/no): ")

    report = {
        "id": report_id_counter,
        "reporter": reporter_name,
        "type": incident_type,
        "priority": priority,
        "description": description,
        "evidence": evidence,
        "status": "For Review"
    }
    
    reports.append(report)
    print("\nReport submitted successfully.")
    print(f"Assigned Report ID: {report['id']}")
    print(f"Current Status: {report['status']}")
    report_id_counter += 1

def review_reports():
    print("\n=== ALL SUBMITTED REPORTS ===")
    if not reports:
        print("No reports submitted yet.")
        return
    
    for r in reports:
        print(f"\nReport ID: {r['id']}")
        print(f"Reporter: {r['reporter']}")
        print(f"Type: {r['type']}")
        print(f"Priority: {r['priority']}")
        print(f"Description: {r['description']}")
        print(f"Evidence: {r['evidence']}")
        print(f"Status: {r['status']}")
        print("-" * 30)

def update_status():
    print("\n=== UPDATE REPORT STATUS ===")
    if not reports:
        print("No reports to update.")
        return
    
    try:
        rid = int(input("Enter Report ID to update: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    for r in reports:
        if r["id"] == rid:
            print(f"Current Status: {r['status']}")
            new_status = input("Enter new status (For Review / In Progress / Resolved): ")
            r["status"] = new_status
            print("Status updated successfully.")
            return
    print("Report ID not found.")

def count_by_status():
    print("\n=== COUNT REPORTS BY STATUS ===")
    if not reports:
        print("No reports submitted yet.")
        return
    
    status_count = {}
    for r in reports:
        status_count[r["status"]] = status_count.get(r["status"], 0) + 1
    
    for status, count in status_count.items():
        print(f"{status}: {count}")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            submit_report()
        elif choice == "2":
            review_reports()
        elif choice == "3":
            update_status()
        elif choice == "4":
            count_by_status()
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()