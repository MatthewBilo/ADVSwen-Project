### Running Tests and Generating Coverage

To run the Python test files:

python3 -m pytest --cov=complex_50_functions --cov-report=term-missing -q

To compile and run the C test files:

gcc -Wall -Wextra -std=c11 --coverage \
    50Functions.c tests_50Functions.c -lm \
    -o 50Functions_tests

./50Functions_tests

Generate coverage reports (for C):

gcov -o . 50Functions.c
gcov -o . tests_50Functions.c
