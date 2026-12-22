topics = []

while True:
    print("\n--- Study Checklist ---")
    print("1. Add study topic")
    print("2. View checklist")
    print("3. Mark topic as done")
    print("4. Remove topic")
    print("5. Exit")

    choice = input("Choose an option (1-5): ").strip()

    if choice == "1":
        title = input("Enter topic or assignment: ").strip()
        if title:
            topics.append({"title": title, "done": False})
            print(f"Added: '{title}'")
        else:
            print("Topic cannot be empty.")

    elif choice == "2":
        if not topics:
            print("Your study checklist is empty.")
        else:
            done_count = sum(1 for item in topics if item["done"])
            print(f"\nProgress: {done_count}/{len(topics)} completed")
            for i, item in enumerate(topics, start=1):
                status = "[x]" if item["done"] else "[ ]"
                print(f"{i}. {status} {item['title']}")

    elif choice == "3":
        if not topics:
            print("No topics to mark as done.")
        else:
            for i, item in enumerate(topics, start=1):
                status = "[x]" if item["done"] else "[ ]"
                print(f"{i}. {status} {item['title']}")
            num = int(input("Enter topic number to mark done: "))
            if 1 <= num <= len(topics):
                topics[num - 1]["done"] = True
                print(f"Marked as done: '{topics[num - 1]['title']}'")
            else:
                print("Invalid topic number.")

    elif choice == "4":
        if not topics:
            print("No topics to remove.")
        else:
            for i, item in enumerate(topics, start=1):
                print(f"{i}. {item['title']}")
            num = int(input("Enter topic number to remove: "))
            if 1 <= num <= len(topics):
                removed = topics.pop(num - 1)
                print(f"Removed: '{removed['title']}'")
            else:
                print("Invalid topic number.")

    elif choice == "5":
        print("Good luck with your studying!")
        break

    else:
        print("Invalid choice. Pick 1 to 5.")