Model: Chat GPT 5.1 (not using API because it costs money, prompted at chatgpt.com), Memory is turned OFF, when a new chat is made, it doesn't know about any other chat.
Method: I created 50 python functions that are all working as they should, these are in the file complex_50_functions.py

New Chat:

For prompt 1: "Can you generate tests for these functions"
Thinking time: 6m 47s

Chat 1:

For prompt 2: "Can you please generate tests for these functions with 100% coverage? If a function needs multiple tests for 100% statement coverage, that is okay. Thank you" with complex_50_functions.py being uploaded
#generating time:
Thinking time: 13m 59s, output: "to=python.exec" ERROR:Error in message stream

For prompt 3: Same as 3, pressed retry.
Thinking time: 13m 21s

For prompt 4: "34, 157, 212, 368, 500, 506, 545, 595, 686, 695, 732, 742 These lines in the file did not get covered. Can you add tests, so these lines get coverage?" 
Thinking time: 5m 57s

For prompt 5: "We're still missing lines 54, 680, 684, 685, and 740. Can you please add test functions to hit coverage on these lines?"
Thinking time: 7m 26s, got coverage down to only 2 missing lines but one of the tests that it generated doesn't work like it thinks it's going to, this causes an error in a test even though it shouldn't

Chat 2:

Prompt 1: "Please generate tests for all these functions. I want 100% statement coverage for every single function in the file. Please return to me a Python file with all the tests."
Thinking time: 15m 35s Errored out

Prompt 2: Pressed try again on prompt 1.
Thinking time: 16m 27s Errored out again

Prompt 3: "Please generate tests for the first 25 functions. I want 100% statement coverage for the first 25 functions in the file. Please return to me a Python file with all the tests."
Thinking time:10m 59s

Prompt 4: "Can you create tests for the functions 26-45 with perfect statement coverage, also?"
Thinking time: 9m 51s


