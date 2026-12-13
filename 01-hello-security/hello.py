# Week 1: strings, variables and f-strings

name = input("Your name: ")
focus = input("What area of security do you work in? ")

tools_planned = 5
weeks = 12
hours_per_week = 1

print()
print("=" * 40)
print(f"Analyst: {name.title()}")
print(f"Focus:   {focus}")
print(f"Plan:    {tools_planned} security tools in {weeks} weeks")
print(f"Total plan time: {weeks * hours_per_week} hours")
print("=" * 40)