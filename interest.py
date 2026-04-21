def calculate_simple_interest(principal, rate, time):
    """
    Calculate simple interest.
    Formula: SI = (P * R * T) / 100
    """
    interest = (principal * rate * time) / 100
    return interest

def main():
    print("--- Simple Interest Calculator ---")
    try:
        p = float(input("Enter Principal amount: "))
        r = float(input("Enter Rate of interest (in %): "))
        t = float(input("Enter Time (in years): "))
        
        si = calculate_simple_interest(p, r, t)
        
        print(f"\nPrincipal: {p}")
        print(f"Rate: {r}%")
        print(f"Time: {t} years")
        print(f"Simple Interest: {si}")
        print(f"Total Amount: {p + si}")
        
    except ValueError:
        print("Error: Please enter valid numeric values.")

if __name__ == "__main__":
    main()
