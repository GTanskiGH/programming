# Name: Grant Tanski
# Date: 2026-11-18
# Program: Paycheck Calculator
# Description: Uses math operations to calculate one's paycheck based on inputs

# Constants
FEDERAL_TAX_RATE = 0.10
STATE_TAX_RATE = 0.035
SOCIAL_SECURITY_RATE = 0.062
MEDICARE_RATE = 0.0145
WEEKS_PER_YEAR = 52

# Input
name = str(input("Employee name: "))
hourly_rate = float(input("Hourly pay rate: "))
week_workload = float(input("Hours worked this week: "))

# Process: Gross pay
gross_pay = hourly_rate * week_workload

# Process: Tax calculations
federal_tax = gross_pay * FEDERAL_TAX_RATE
state_tax = gross_pay * STATE_TAX_RATE 
social_security_tax = gross_pay * SOCIAL_SECURITY_RATE
medicare_tax = gross_pay * MEDICARE_RATE

# Process: Amount after tax
taken_out = federal_tax + state_tax + social_security_tax + medicare_tax
net_pay = gross_pay - taken_out
percent_kept = net_pay / gross_pay * 100

# Process: Yearly rate
yearly_gross = gross_pay * WEEKS_PER_YEAR
yearly_net = net_pay * WEEKS_PER_YEAR

# Output
print("=" * 32)
print(f"PAY STUB: {name}")
print("=" * 32)
print(f"Hours worked:      {week_workload:.1f}")
print(f"Hourly rate:       ${hourly_rate:.2f}")
print(f"Gross pay:         ${gross_pay:.2f}")
print("-" * 32)
print(f"Federal tax (10%): ${federal_tax:.2f}")
print(f"State tax (3.5%):  ${state_tax:.2f}")
print(f"Social Security:   ${social_security_tax:.2f}")
print(f"Medicare:          ${medicare_tax:.2f}")
print(f"Total taken out:   ${taken_out:.2f}")
print("-" * 32)
print(f"NET PAY:           ${net_pay:.2f}")
print("=" * 32)
print(f"You keep {percent_kept:.2f}% of what you earn.")
print(f"Yealry gross: ${yearly_gross:.2f}")
print(f"Yearly net:   ${yearly_net:.2f}")
