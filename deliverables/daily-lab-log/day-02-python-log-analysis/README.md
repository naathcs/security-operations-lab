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

1. Using a library to starte the usernames and assign a zero value to each user so the value count can be imcremeted. Then checking each for the usernames and in each username, looking for the `FAILURE` action. Every failure is count per user, and at the end, the library is printed with each user and its failure count.
2. The same logic is used from the username grouped count, but instead of focusing on grouping the failures by username, the code focus on grouping by IP address. The outcome is similar to the previous exercise, with the difference being the IP as the output count instead of the username.
3. The highest count started with the same logic from both previous exercises. The addition to this is the `sorted` function that will get all the values, from highest to lowest, then get the first item on the sorted list and display the IP address and the count of failures for that IP.

## Practice 05

Create `triage report` file.

1. Add counts for all event_type values using a dictionary.
2. Count failed-login events by source IP and print descending order.
3. If there are no failures, print a clear 'No failed login events found' message.
4. Keep the input file path in one variable at the top.

**Optional:** Handle `FileNotFoundError` with `try/except` and print a helpful message.

### Answer

1. Using a *for loop* to check each row, then inside the loop, add an *if statement* where it checks for specific actions such as `FAILURE` and `SUCCESS` and increment the counter. Once all the lines are checked, the loop is broken and a couple of lines are printed with the count for each action type, including the total and the action type by user. `Action` is the equivalent of `event type` in the csv file, while event type refers to the authentication processes, which was also check with a *for loop* and *if statement* following the same logic and print the count for each process along with the authentication by user.
2. A similar logic was used with *for loop* and *if statement*, but user count was replaced by the `source IP` count, and after the loop break, it only prints the fails per IP address.
3. Adding a *if statement* to the code, that check if the variable that counts the fails is empty. If so, a message is displayed.
4. After trying all the sections with a path variable being called, the path variable is at the top of the page and is called throughout the code whenever is needed.

**Optional:** A *try/except* was added to the code to handle the `FileNotFoundError` and instead of the code crashing, a message appears so the user can check if the path in the code is correct. 

## Final Thoughts

For this section, it was interesting to try and exercise all the practices into a more compacted code instead of several sections repeating itself to be an outcome that is one or two lines different from the previous one.

The goal not only being to be able to compact the code for a more readable and easy way, but to understand the analysis of security data using Python. From a simple path import to analyzing an information or action by IP and how the amount of repetition can be flagged as critical.


## References

- [Python functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [List comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)
- [CSV DictReader/DictWriter](https://docs.python.org/3/library/csv.html)
- [Sorting](https://docs.python.org/3/howto/sorting.html)
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
- [NIST SP 800-61 Rev. 2, incident handling foundations](https://csrc.nist.gov/pubs/sp/800/61/r2/final) (older revision; foundational reading)