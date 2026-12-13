# Lab Log

## Day 02 - Python Log Analysis and Basic Triage

Turn raw synthetic events into a repeatable summary and cautious triage observations.

### Objectives

- Use functions to reuse code and test behavior.
- Load and filter CSV data.
- Group failed events by username and source IP.
- Build a simple triage report and explain its limitations.
- Practice Tier 1: evidence, context, next steps, and escalation.

**Python version:** 3.13.7

## Practice 01 

Create a short script that counts CSV rows.

### Answer

A simple script to count the amount of rows inside the file and print the total.

## Practice 02

1. Write is_auth_event(row), returning True for login_failed OR login_success.
2. Test each function with at least three dictionaries, including one missing event_type.
3. Explain why the missing-field test returns False rather than assuming it is a failure.

### Answer

File `src/day2_functions.py`

1. Following the code example, a function is created to return `True` if the auth is a success or a failure, anything else should return `False`. Different from the example code, the return of the authentication have the addition of an `OR` statement where the condition of *login_success* is added. Then the function is checked three times, one with a *login_success* , one with a *login_failed* and a blank entrance where the expected result is `False`.

![alt text](funcOutput.png)

2. Using the `data/security_events.csv` file to test the function, I adapted the code to match the entries from the file. Starting with an *if statement*  that will check for the `event_type`, and in case it is true it will check for the success or failure in the authentication and return `True` for either one. Anything different than an authentication event will return `False.

3. The missing field in the second test returns a False because the function is still being called, and there is a possibility where the function is called correctly and the row is empty or the event has missing information resulting in a `False` return. In sum, the function is being called correctly, but being empty returns False because the blank value doesn't meet the conditions.

## Practice 03

Store records in a list. 

1. Run the available code and print the first three records.
2. Print the CSV column name using `event[0].keys()`.

### Answer

1. To run the first three records from the `security_events.csv` file, it was used a *while loop* to count to the third index and return the entire row fo each count.
2. A simple `print()` command to pri

## Practice 04

1. Print the grouped counts sorted by username.
2. Group failed events by source_ip instead.
3. Identify the IP with the highest failure count; make ties visible.

**Note:** The missing/blank usernames are grouped as unknown by this script—this is a data-handling choice, not proof about identity.

### Answer

