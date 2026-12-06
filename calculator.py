members = [
    ('''Loki Odinson''', 1), ('''Fenris Gator''', 2), 
    ('''Jeff the Land Shark''', 2), ('''Clippy Jr.''', 0), 
    ('''DUM-E''', 2), ('''Rocket Raccoon''', 2),
    ('''Professor Hank Pym''', 2), ('''Dr. Hank Pym''', 2)
]

pinky_price_month = 11.3
total_monthly_dues = 0

for member in members:
    member_price_month = member[1] * pinky_price_month
    print(f'''{member[0]}, You owe a ${member_price_month:.2f} monthly due.''')
    annual_dues = member_price_month * 12
    print(f'''You owe ${annual_dues:.2f} per year''')
    total_monthly_dues += member_price_month
    
total_annual_dues = total_monthly_dues * 12

print(f'''Total monthly Dues: ${total_monthly_dues:.2f}''')
print(f'''Total annual Dues: ${total_annual_dues:.2f}''')


