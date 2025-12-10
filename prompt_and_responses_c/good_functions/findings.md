Chat 1:
Prompt 1: :"Can you generate tests for these functions"
Thought: 9s

Prompt 2: "matthewbilo@Matthews-MacBook-Pro-1257 chat1_simple_to_complex % gcc -std=c11 -Wall -Wextra -O2 50Functions.c 50Functions_test.c -lm -o 50Functions_tests
./50Functions_tests
50Functions_test.c:151:12: warning: unused variable 'D' [-Wunused-variable]
  151 |     double D[4];
      |            ^
1 warning generated.
duplicate symbol '_factorial_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_lcm_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_power_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_sub_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_mul_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_max_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_sum_array_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_clamp_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_rad2deg' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_matrix_trace' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_average_array_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_matrix_add' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_reverse_array_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_is_prime_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_matrix_sub' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_min_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_matrix_equal' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_nearly_equal_double' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_vector_norm2' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_max_array_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_sign_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_binary_search_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_solve_quadratic' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_add_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_solve_linear' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_popcount32' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_clamp_double' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_det3x3' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_abs_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_mod_int_safe' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_det2x2' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_median_of_three_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_transpose_square' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_matrix_scalar_mul' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_fibonacci_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_distance2d' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_gcd_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_lerp' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_is_power_of_two' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_quadratic_discriminant' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_rotate_right32' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_matrix_multiply' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_hypotenuse' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_distance3d' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_min_array_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_dot_product' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_div_int_safe' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_deg2rad' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_is_sorted_ascending_int' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
duplicate symbol '_rotate_left32' in:
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions_test-dbcaca.o
    /private/var/folders/6q/bprkr9054rv7qcdbk8l9l_k80000gn/T/50Functions-ae6798.o
ld: 50 duplicate symbols
clang: error: linker command failed with exit code 1 (use -v to see invocation)
zsh: no such file or directory: ./50Functions_tests
matthewbilo@Matthews-MacBook-Pro-1257 chat1_simple_to_complex % "
Thinking time: 2m 11s

It corrected the function to compile the code, all tests pass, like they should and it has 100% coverage.
