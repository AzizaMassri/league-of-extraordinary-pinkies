# Library loading
import csv
import sys

# duplicate member function

def member_exists(members, target):
    for member in members:
        if target.lower() == member['''name'''].lower():
            return True
    return False

# CSV loading and validation function

def load_members(csv_file):
    members = []
    try:
        with open(csv_file, newline='''''') as f:
            reader = csv.reader(f)
            header = next(reader)
            if header != ['''name''', '''pinkies''']:
                print('''Your header isn't correct''')
                sys.exit(1)
            for row in reader:
                number_of_columns = len(row)
                if number_of_columns != 2:
                    print('''Your column count is incorrect, oh wise one. Fix your file.''')
                    sys.exit(1)
                member = {'''name''': row[0], '''pinkies''': int(row[1])}
                if member['''pinkies'''] < 0:
                    print('''Members cannot have negative pinkies!! Fix your csv file''')
                    sys.exit(1)
                if member_exists(members, member['''name''']):
                    print('''Your data has a duplicate member.''')
                    sys.exit(1)
                members.append(member)
    except FileNotFoundError:
        print('''President Loki, you've lost your members''')
        sys.exit(1)
    except ValueError:
        print('''Invalid pinky count in membership file. Please correct the file.''')
        sys.exit(1)
    except StopIteration:
        print('''Thanos snapped on your membership data, find your missing members.''')
        sys.exit(1)
    return members

# Dues calculation function

def calculate_dues(members):
    pinky_price_month = 11.3
    total_monthly_dues = 0
    results = []

    for member in members:
        if member['''pinkies'''] == 0:
            continue
        member_price_month = member['''pinkies'''] * pinky_price_month
        annual_dues = member_price_month * 12
        total_monthly_dues += member_price_month
        results.append((member['''name'''], member_price_month, annual_dues))

    total_annual_dues = total_monthly_dues * 12

    return results, total_monthly_dues, total_annual_dues

# Member statistics calculation function

def calculate_stats(members):
    results, total_monthly_dues, total_annual_dues = calculate_dues(members)
    total_member_count = len(members)
    total_paying_dues = len(results)
    total_qualifying_pinkies = 0
    for member in members:
        total_qualifying_pinkies += member['''pinkies''']
    return total_member_count, total_paying_dues, total_qualifying_pinkies, total_monthly_dues, total_annual_dues

# Dues display function

def display_dues(members):
    results, _, _ = calculate_dues(members)
    for member_name, member_price_month, annual_dues in results:
        print(f'''{member_name}, You owe a ${member_price_month:.2f} monthly due.''')
        print(f'''You owe ${annual_dues:.2f} per year''')

# Member statistics display function

def display_stats(members):
    total_member_count, total_paying_dues, total_qualifying_pinkies, total_monthly_dues, total_annual_dues = calculate_stats(members)
    print(f'''Total registered members: {total_member_count}''')
    print(f'''Total dues-paying members: {total_paying_dues}''')
    print(f'''Total qualifying pinkies: {total_qualifying_pinkies}''')
    print(f'''Total monthly Dues: ${total_monthly_dues:.2f}''')
    print(f'''Total annual Dues: ${total_annual_dues:.2f}''')

# Member registration and validation function

def register_member(members, csv_file):
    while True:
        try:
            new_member_name = input('''Enter member name: ''').split()
            new_member_name = ''' '''.join(new_member_name)
            duplicate_found = member_exists(members, new_member_name)
            if duplicate_found == True:
                print('''Member already exists.''')
                continue
            if len(new_member_name) == 0:
                print('''Even Groot has a name. Try again.''')
                continue
            letter_count = 0
            for char in new_member_name:
                if char.isalpha():
                    letter_count += 1
            if letter_count < 1:
                print('''The TVA requires at least one letter.''')
                continue
            new_member_pinkies = int(input('''Enter qualifying pinky count: '''))
            if new_member_pinkies < 0:
                print('''Members cannot have negative pinkies!''')
                continue
            with open(csv_file, '''a''', newline ='''''') as f:
                writer = csv.writer(f)
                writer.writerow([new_member_name, new_member_pinkies])
            new_member = {'''name''': new_member_name, '''pinkies''': new_member_pinkies}
            members.append(new_member)
            break
        except ValueError:
            print('''Please enter a whole number.\ni.e. 2 not two or 2.0''')
        except OSError:
            print('''The multiverse is collapsing, cannot add new member.''')
            sys.exit(1)

# Declare csv and load members

csv_file = '''members.csv'''
members = load_members(csv_file)

# Admin Panel to display dues and add new members

while True:
    option_1 = '''1. Register a new member'''
    option_2 = '''2. View member statistics'''
    option_3 = '''3. View member dues'''
    option_4 = '''4. Exit'''

    print(option_1)
    print(option_2)
    print(option_3)
    print(option_4)
    choice = input('''Select an option: ''')

    if choice == '''1''':
        register_member(members, csv_file)
        display_dues(members)
        display_stats(members)
    elif choice == '''2''':
        display_stats(members)
    elif choice == '''3''':
        display_dues(members)
    elif choice == '''4''':
        break
    else:
        print('''You've made an invalid selection.''')


