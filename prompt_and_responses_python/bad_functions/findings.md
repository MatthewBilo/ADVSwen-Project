Model: Chat GPT 5.1 (not using API because it costs money, prompted at chatgpt.com), Memory is turned OFF, when a new chat is made, it doesn't know about any other chat.
Method: I created 50 python functions that have some errors in them, these are in the file complex_50_functions.py

Chat 1:

Prompt 1:Can you generate some tests for these functions? Please give me the Python file with the tests.
Think time: 6m 41s, caught the errors in Function: 1, 17, and 36. 

Prompt 2: Can you please generate tests for these functions with 100% coverage? If a function needs multiple tests for 100% statement coverage, that is okay. Thank you
Think time: 13m 19s

Chat 2:

Prompt 1: Can you please generate tests for these functions with 100% coverage? If a function needs multiple tests for 100% statement coverage, that is okay.  The code is unchecked and may not work. Create tests that will fail if the code is wrong. Thank you.
Think time: 9m 11s
It caught most of the errors

Prompt 2: There are some functions that you missed, can you try and find other functions that aren't working right and generate tests for them that fail.
Think time: 5m 27s
I didn't catch any more errors in the code, it just created more tests for the errors it already caught. 


Chat 3:
Prompt 1: "I uploaded a file containing Python functions. I made these functions by hand, and they may have problems. Please follow the logic of the comment about what the function is supposed to do, and make sure it does what the function says. Please write tests that get 100% statement coverage on the code, and if the function is wrong, then create a test that will fail. Please put the function number in the test name."
Got all of them.
Thinking Time: 10m 11s

Chat 4:
Prompt 1: "Can you generate 100% test coverage for this code?"
Thinking time: 14m 35s
Crashed

Prompt 2: Pressed Retry for prompt 1.
Thinking time: 8m 43s
Got all of them except 42.





