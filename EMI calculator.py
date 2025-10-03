import pandas as pd

def calculate_emi(principal, annual_rate, years):
    """Calculate EMI using standard formula."""
    monthly_rate = annual_rate / (12 * 100)  
    months = years * 12

    emi = (principal * monthly_rate * (1 + monthly_rate)**months) / ((1 + monthly_rate)**months - 1)
    return emi, months

def generate_amortization_schedule(principal, annual_rate, years):
    """Generate month-wise payment schedule as DataFrame."""
    emi, months = calculate_emi(principal, annual_rate, years)
    balance = principal
    monthly_rate = annual_rate / (12 * 100)

    schedule = []
    for m in range(1, months + 1):
        interest = balance * monthly_rate
        principal_component = emi - interest
        balance -= principal_component
        schedule.append([m, round(emi, 2), round(principal_component, 2), round(interest, 2), round(balance, 2)])

    return pd.DataFrame(schedule, columns=["Month", "EMI", "Principal Paid", "Interest Paid", "Remaining Balance"])

if __name__ == "__main__":
    print("===== Loan EMI Calculator =====")
    principal = float(input("Enter loan amount (₹): "))
    annual_rate = float(input("Enter annual interest rate (%): "))
    years = int(input("Enter loan tenure (years): "))

    emi, months = calculate_emi(principal, annual_rate, years)
    print(f"\nMonthly EMI = ₹{emi:.2f} for {months} months")

    df = generate_amortization_schedule(principal, annual_rate, years)
    print("\n--- Amortization Schedule (First 12 Months) ---")
    print(df.head(12))   

    df.to_excel("loan_amortization_schedule.xlsx", index=False)
    print("\n✅ Full amortization schedule saved as 'loan_amortization_schedule.xlsx'")
