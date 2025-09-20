
def calculate_tax(taxable_income: float, total_tax: float = 0) -> float:
    slab = 400000
    if taxable_income <= slab:
        return total_tax
    if taxable_income > 2400000:
        over_the_top = (taxable_income - 2400000)
        total_tax = over_the_top * .3 # 30 % tax 
        taxable_income = taxable_income - over_the_top
        return calculate_tax(taxable_income, total_tax)
    if taxable_income > 2000000:
        tax_per_slab = slab * .25 # 25 % tax
        total_tax = total_tax + tax_per_slab
        taxable_income = taxable_income - slab
        return calculate_tax(taxable_income, total_tax)
    if taxable_income > 1600000:
        tax_per_slab = slab * .20 # 20 % tax
        total_tax = total_tax + tax_per_slab
        taxable_income = taxable_income - slab
        return calculate_tax(taxable_income, total_tax)
    if taxable_income > 1200000:
        tax_per_slab = slab * .15 # 15 % tax
        total_tax = total_tax + tax_per_slab
        taxable_income = taxable_income - slab
        return calculate_tax(taxable_income, total_tax)
    if taxable_income > 800000:
        tax_per_slab = slab * .10 # 10 % tax
        total_tax = total_tax + tax_per_slab
        taxable_income = taxable_income - slab
        return calculate_tax(taxable_income, total_tax)
    if taxable_income > 400000:
        tax_per_slab = slab * .05 # 5 % tax
        total_tax = total_tax + tax_per_slab
        taxable_income = taxable_income - slab
        return calculate_tax(taxable_income, total_tax)

def calculate_in_hand(ctc: int) -> int:
    gross_income = .9495698 * ctc
    basic_in_year = .315932382 * gross_income
    nps_in_year = .14 * basic_in_year
    pf_in_year = .12 * basic_in_year
    total_deduction = nps_in_year + pf_in_year 
    professional_tax = 200 * 12
    taxable_income = gross_income - total_deduction - professional_tax - 75000 # standard deduction
    total_tax = calculate_tax(taxable_income)
    total_in_hand_salary_in_year = gross_income - total_deduction - total_tax - professional_tax
    total_salary_in_month = total_in_hand_salary_in_year / 12
    total_pension_deduction_in_month = total_deduction / 12
    print(f"Total Tax Deduction in a Month: {total_tax/12}")
    print(f"Total Pension deduction: {total_pension_deduction_in_month}")
    print(f"In hand Salary: {total_salary_in_month}")



