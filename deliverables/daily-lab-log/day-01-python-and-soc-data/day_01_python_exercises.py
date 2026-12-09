# DAY 01 - PYTHON AND SOC DATA
# Practice 01

# ============== CODE ==============
analyst = 'Analyst 01'
alert_count = 4

print(analyst)
print(alert_count + 1)
print(type(analyst))
print(type(alert_count))
print('Failed logins: ' + str(alert_count))

# ============== ANSWER BELOW THIS LINE ==============
# Item 1
alert_count = 7
print(alert_count + 3) # Result should be 10

# Item 2
print('Login attempts:' + alert_count) # Need to return a TypeError

# Item 3
print('Login attempts:' + str(alert_count)) # should return a value instead of error

# Practice 02

# ============== CODE ==============
event_types = ['login_failed', 'login_success', 'dns_query']
print(event_types[0])
print(len(event_types))

event = {'event_type': 'login_failed', 'username': 'alex', 'source_ip': '192.0.2.10'}
print(event['event_type'])
print(event.get('username'))
print(event.get('missing_field'))

# ============== ANSWER BELOW THIS LINE ==============
# Item 01
event['host_key'] = 'LAPTOP-01'

# Item 02
print(event['missing_field'])


# Practice 03

# ============== CODE ==============
attempts = 5
if attempts >=5:
    print('Review repeated authentication failures')
else:
    print('Threshold not reached')

for event_type in event_types:
    print(event_type)

# ============== ANSWER BELOW THIS LINE ==============
def check_threshold(attempts):
    if attempts >= 3:
        print('Review repeated authentication failures')
    else:
        print('Threshold not reached')

    for event_type in event_types:
        print(event_type)

check_threshold(2)
check_threshold(3)
check_threshold(6)