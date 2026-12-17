val = 377.67

currency = {
    "100 bill": 100,
    "50 bill": 50,
    "20 bill": 20,
    "10 bill": 10,
    "5 bill": 5,
    "1 bill": 1,
    "quarter": 0.25,
    "dime": 0.10,
    "nickel": 0.05,
    "penny": 0.01
}


for curr, value in currency.items():
    if val > value:
        print(f"{int(val//value)}, {curr}")
        val = val%value
