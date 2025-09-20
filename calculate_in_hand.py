import sys

def calculate_tax(taxable_income: float, total_tax: float = 0) -> float:
    """
    Args:
        taxable_income: float | income on which tax will be applied ( this is what is left after all the deductions are substracted such as NPS or PF etc)
        total_tax: float | this is set to default 0 and must not be passed while calling this function

    Returns:
        total_tax: int | Total Tax that you need to pay to the government
    """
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
    """
    Calculates in hand salary ( month ) for a given CTC ( year )
    I have made following assumptions to maximise tax savings:

    14% of basic for NPS

    12% of basic for PF

    Args:
        ctc: int | Cost to company
    
    """    
    gross_income = .9495698 * ctc # considering 94.95% of CTC for gross income
    basic_in_year = .315932382 * gross_income # considering 31.59% of gross income for basic
    nps_in_year = .14 * basic_in_year # considering 14% of basic for NPS Contribution
    pf_in_year = .12 * basic_in_year # considering 12% of basic for PF Contribution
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


if __name__ == "__main__":
    ctc = int(sys.argv[1])
    calculate_in_hand(ctc)
