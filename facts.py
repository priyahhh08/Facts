facts = [
    ("Father", "Jhon", "Alice"),
    ("Mother", "Mary", "Alice"),
    ("Father", "Jhon", "Bob"),
    ("Brother", "Bob", "Alice"),
    ("Sister", "Alice", "Bob")
]

def query_fact(relation, person1, person2):
    relation = relation.lower()
    person1 = person1.lower()
    person2 = person2.lower()
    
    print("\nMatching facts:")
    found = False
    
    for fact in facts:
        rel_match = (relation == "?" or fact[0].lower() == relation)
        p1_match = (person1 == "?" or fact[1].lower() == person1)
        p2_match = (person2 == "?" or fact[2].lower() == person2)
        
        if rel_match and p1_match and p2_match:
            print(f"{fact[0]}({fact[1]}, {fact[2]})")
            found = True

    if not found:
        print("No matching facts found.")

def main():
    print("----- Simple Query Facts -----")
    print("Use '?' to match anything in a query.")
    print("Example: relation=Father, person1=?, person2=Alice\n")
    
    while True:
        relation = input("Enter relation (or ? to match any): ").strip()
        person1 = input("Enter first person (or ?): ").strip()
        person2 = input("Enter second person (or ?): ").strip()
        
        query_fact(relation, person1, person2)
        
        again = input("\nDo you want to query again? (yes/no): ").strip().lower()
        if again != "yes":
            print("Exiting.")
            break

if __name__ == "__main__":
    main()
