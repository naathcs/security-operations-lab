import csv
failed_count = 0
success_count = 0
auth_count =0

# ========== CODE ==========
with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

# ========== ANSWER BELOW ==========

    for row in reader:
        if row.get('event_type') == 'AUTH' and row.get('action') == 'FAILURE':
            failed_count += 1
# Item 01
        if row.get('event_type') == 'AUTH' and row.get('action') == 'SUCCESS':
            success_count += 1
            
# Item 02
        if row.get('event_type') == 'AUTH':
                    auth_count += 1
    print('Failed login events: ', failed_count)
    print('Successful login events: ', success_count)
    print('Total Authentication events: ', auth_count)

# Item 03
with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    userDict = {}

    for row in reader:
        username = row['username']
        userDict[username] = 0

with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        username = row['username']

        if row['action'] == 'FAILURE':
            userDict[username] += 1


for username, failures in userDict.items():
    print(f'User: {username} | Failures: {failures}')
