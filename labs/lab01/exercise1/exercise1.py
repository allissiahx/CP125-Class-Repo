# Lab 01 Exercise 1: Road Trip Budgeter
def is_budget_sufficient(one_way_km, budget):
    distance = one_way_km * 2
    total_litre = distance / 10
    cost = total_litre * 2
    if cost <= budget:
        return print("True")
    else:
        return print("False")

is_budget_sufficient (100, 40)
is_budget_sufficient (100, 39)