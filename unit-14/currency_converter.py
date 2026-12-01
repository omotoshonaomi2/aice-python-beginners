amount = float(input("Enter amount in Naira: "))

usd_rate = 0.00065
gbp_rate = 0.00050

usd = amount * usd_rate
gbp = amount * gbp_rate

print(f"Amount in Naira: NGN {amount:,.2f}")
print(f"Amount in Dollars: USD {usd:,.2f}")
print(f"Amount in Pounds: GBP {gbp:,.2f}")
