/* tests_50Functions.c
 *
 * Build example:
 *     gcc -Wall -Wextra -std=c11 50Functions.c tests_50Functions.c -lm -o tests
 * or:
 *     gcc -Wall -Wextra -std=c11 tests_50Functions.c -lm -o tests
 *     (if tests_50Functions.c #includes "50Functions.c")
 */

#include <assert.h>
#include <math.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

#include "50Functions.h"   /* or change to "50Functions.h" + link separately */

static const double EPS = 1e-9;

/* ---------- Helpers ---------- */
static int test_failures = 0;

static void assert_double_close(double expected, double actual, double eps, const char *msg) {
    double diff = fabs(expected - actual);
    if (diff > eps) {
        fprintf(stderr,
                "ASSERT FAILED: %s\n  expected = %.15g, actual = %.15g, diff = %.15g (eps = %.15g)\n",
                msg, expected, actual, diff, eps);
        // assert(0);
        test_failures++;
    }
}

/* ---------- 1–10 ---------- */

static void test_add_sub_mul_div_mod_abs_min_max_clamp_factorial(void) {
    /* 1. add_int */
    assert(add_int(2, 3) == 5);
    assert(add_int(-5, 5) == 0);

    /* 2. sub_int */
    assert(sub_int(5, 2) == 3);
    assert(sub_int(2, 5) == -3);

    /* 3. mul_int */
    assert(mul_int(3, 4) == 12);
    assert(mul_int(-3, 4) == -12);

    /* 4. div_int_safe (returns 0 if b == 0) */
    assert(div_int_safe(10, 2) == 5);
    assert(div_int_safe(7, 0) == 0);

    /* 5. mod_int_safe */
    assert(mod_int_safe(10, 3) == 1);
    assert(mod_int_safe(10, 0) == 0);

    /* 6. abs_int */
    assert(abs_int(5) == 5);
    assert(abs_int(-5) == 5);
    assert(abs_int(0) == 0);

    /* 7. max_int */
    assert(max_int(2, 3) == 3);
    assert(max_int(3, 2) == 3);
    assert(max_int(-1, -5) == -1);

    /* 8. min_int */
    assert(min_int(2, 3) == 2);
    assert(min_int(3, 2) == 2);
    assert(min_int(-1, -5) == -5);

    /* 9. clamp_int */
    assert(clamp_int(5, 0, 10) == 5);
    assert(clamp_int(-1, 0, 10) == 0);
    assert(clamp_int(11, 0, 10) == 10);

    /* 10. factorial_int */
    assert(factorial_int(-1) == 0);  /* defined as 0 for n < 0 */
    assert(factorial_int(0) == 1);
    assert(factorial_int(1) == 1);
    assert(factorial_int(5) == 120);
}

/* ---------- 11–15 ---------- */

static void test_fibonacci_power_prime_gcd_lcm(void) {
    /* 11. fibonacci_int */
    assert(fibonacci_int(-1) == -1);
    assert(fibonacci_int(0) == 0);
    assert(fibonacci_int(1) == 1);
    assert(fibonacci_int(10) == 55);

    /* 12. power_int */
    assert(power_int(2, 0) == 1);
    assert(power_int(2, 3) == 8);
    assert(power_int(5, 4) == 625);
    assert(power_int(2, -1) == 0);  /* spec: returns 0 for exp < 0 */

    /* 13. is_prime_int */
    assert(!is_prime_int(-1));
    assert(!is_prime_int(0));
    assert(!is_prime_int(1));
    assert(is_prime_int(2));
    assert(is_prime_int(3));
    assert(!is_prime_int(4));
    assert(is_prime_int(17));
    assert(!is_prime_int(18));

    /* 14. gcd_int */
    assert(gcd_int(0, 0) == 0);
    assert(gcd_int(10, 0) == 10);
    assert(gcd_int(0, -10) == 10);
    assert(gcd_int(54, 24) == 6);
    assert(gcd_int(-54, 24) == 6);

    /* 15. lcm_int */
    assert(lcm_int(0, 5) == 0);
    assert(lcm_int(4, 6) == 12);
    assert(lcm_int(-4, 6) == -12);   /* function does not take abs; contract is (a/g)*b */
}

/* ---------- 16–19 ---------- */

static void test_array_average_sum_min_max(void) {
    int arr1[] = {1, 2, 3, 4, 5};
    int arr2[] = {-1, -2, -3};

    /* 16. average_array_int */
    assert_double_close(0.0, average_array_int(arr1, 0), EPS, "average_array_int n <= 0");
    assert_double_close(3.0, average_array_int(arr1, 5), EPS, "average_array_int simple");
    assert_double_close(-2.0, average_array_int(arr2, 3), EPS, "average_array_int negative");

    /* 17. sum_array_int */
    assert(sum_array_int(arr1, 5) == 15);
    assert(sum_array_int(arr2, 3) == -6);
    assert(sum_array_int(arr1, 0) == 0);

    /* 18. max_array_int */
    assert(max_array_int(arr1, 5) == 5);
    assert(max_array_int(arr2, 3) == -1);
    assert(max_array_int(arr1, 0) == 0);

    /* 19. min_array_int */
    assert(min_array_int(arr1, 5) == 1);
    assert(min_array_int(arr2, 3) == -3);
    assert(min_array_int(arr1, 0) == 0);
}

/* ---------- 20–27 ---------- */

static void test_dot_and_basic_matrices(void) {
    /* 20. dot_product */
    double a[] = {1.0, 2.0, 3.0};
    double b[] = {4.0, 5.0, 6.0};
    assert_double_close(0.0, dot_product(a, b, 0), EPS, "dot_product n <= 0");
    assert_double_close(32.0, dot_product(a, b, 3), EPS, "dot_product basic");

    /* 21/22/23. matrix_add/matrix_sub/matrix_scalar_mul (2x2) */
    double A[4] = {1, 2,
                   3, 4};
    double Bm[4] = {5, 6,
                    7, 8};
    double C[4] = {0};
    double D[4] = {0};
    double E[4] = {0};

    matrix_add(A, Bm, C, 2, 2);
    assert_double_close(6, C[0], EPS, "matrix_add");
    assert_double_close(8, C[1], EPS, "matrix_add");
    assert_double_close(10, C[2], EPS, "matrix_add");
    assert_double_close(12, C[3], EPS, "matrix_add");

    matrix_sub(Bm, A, D, 2, 2);
    assert_double_close(4, D[0], EPS, "matrix_sub");
    assert_double_close(4, D[1], EPS, "matrix_sub");
    assert_double_close(4, D[2], EPS, "matrix_sub");
    assert_double_close(4, D[3], EPS, "matrix_sub");

    matrix_scalar_mul(A, 2.0, E, 2, 2);
    assert_double_close(2, E[0], EPS, "matrix_scalar_mul");
    assert_double_close(4, E[1], EPS, "matrix_scalar_mul");
    assert_double_close(6, E[2], EPS, "matrix_scalar_mul");
    assert_double_close(8, E[3], EPS, "matrix_scalar_mul");

    /* 24. matrix_trace (2x2) */
    assert_double_close(1 + 4, matrix_trace(A, 2), EPS, "matrix_trace 2x2");

    /* 25. matrix_equal */
    double F[4] = {1.0 + 1e-10, 2.0,
                   3.0, 4.0};
    assert(matrix_equal(A, A, 2, 2, 1e-12));
    assert(matrix_equal(A, F, 2, 2, 1e-9));
    assert(!matrix_equal(A, F, 2, 2, 1e-12));

    /* 27. transpose_square */
    double AT[4] = {0};
    transpose_square(A, AT, 2);
    assert_double_close(1, AT[0], EPS, "transpose_square");
    assert_double_close(3, AT[1], EPS, "transpose_square");
    assert_double_close(2, AT[2], EPS, "transpose_square");
    assert_double_close(4, AT[3], EPS, "transpose_square");
}

/* ---------- 26. matrix_multiply (separate, since it's more complex) ---------- */

static void test_matrix_multiply(void) {
    /* A: 2x3, B: 3x2, C: 2x2
     * A = [1 2 3
     *      4 5 6]
     * B = [7  8
     *      9 10
     *     11 12]
     * C = A*B =
     * [ 58  64
     *  139 154]
     */
    double A[6] = {1, 2, 3,
                   4, 5, 6};
    double B[6] = {7, 8,
                   9, 10,
                   11, 12};
    double C[4] = {0};

    matrix_multiply(A, B, C, 2, 3, 2);

    assert_double_close(58, C[0], EPS, "matrix_multiply C[0]");
    assert_double_close(64, C[1], EPS, "matrix_multiply C[1]");
    assert_double_close(139, C[2], EPS, "matrix_multiply C[2]");
    assert_double_close(154, C[3], EPS, "matrix_multiply C[3]");
}

/* ---------- 28–33 ---------- */

static void test_small_dets_norm_distance_lerp(void) {
    /* 28. det2x2 */
    double A2[4] = {1, 2,
                    3, 4};
    assert_double_close(-2.0, det2x2(A2), EPS, "det2x2");

    /* 29. det3x3 */
    double A3[9] = {1, 2, 3,
                    0, 1, 4,
                    5, 6, 0};
    /* determinant manually = 1*(1*0 - 4*6) - 2*(0*0 - 4*5) + 3*(0*6 - 1*5) = -24 + 40 - 15 = 1 */
    assert_double_close(1.0, det3x3(A3), EPS, "det3x3");

    /* 30. vector_norm2 */
    double v[] = {3.0, 4.0};
    assert_double_close(5.0, vector_norm2(v, 2), EPS, "vector_norm2");
    assert_double_close(0.0, vector_norm2(v, 0), EPS, "vector_norm2 n=0");

    /* 31. distance2d */
    assert_double_close(5.0, distance2d(0, 0, 3, 4), EPS, "distance2d");

    /* 32. distance3d */
    assert_double_close(sqrt(1.0 + 4.0 + 9.0),
                        distance3d(0, 0, 0, 1, 2, 3),
                        EPS,
                        "distance3d");

    /* 33. lerp */
    assert_double_close(0.0, lerp(0.0, 10.0, 0.0), EPS, "lerp t=0");
    assert_double_close(10.0, lerp(0.0, 10.0, 1.0), EPS, "lerp t=1");
    assert_double_close(5.0, lerp(0.0, 10.0, 0.5), EPS, "lerp t=0.5");
}

/* ---------- 34–37 ---------- */

static void test_clamp_double_nearly_equal_deg_rad(void) {
    /* 34. clamp_double: clamp x to [min_val, max_val] */
    assert_double_close(5.0, clamp_double(5.0, 0.0, 10.0), EPS, "clamp_double inside");
    assert_double_close(0.0, clamp_double(-1.0, 0.0, 10.0), EPS, "clamp_double below");
    assert_double_close(10.0, clamp_double(11.0, 0.0, 10.0), EPS, "clamp_double above");

    /* 35. nearly_equal_double */
    assert(nearly_equal_double(1.0, 1.0 + 1e-10, 1e-9));
    assert(!nearly_equal_double(1.0, 1.01, 1e-3));

    /* 36. deg2rad and 37. rad2deg (round-trip) */
    double pi = 3.14159265358979323846;
    assert_double_close(pi, deg2rad(180.0), 1e-12, "deg2rad 180");
    assert_double_close(180.0, rad2deg(pi), 1e-12, "rad2deg pi");

    double angle_deg = 37.0;
    double angle_rad = deg2rad(angle_deg);
    assert_double_close(angle_deg, rad2deg(angle_rad), 1e-10, "deg<->rad round trip");
}

/* ---------- 38–41 ---------- */

static void test_hypotenuse_and_equations(void) {
    /* 38. hypotenuse: sqrt(a^2 + b^2) */
    assert_double_close(5.0, hypotenuse(3.0, 4.0), EPS, "hypotenuse 3-4-5");
    assert_double_close(13.0, hypotenuse(5.0, 12.0), EPS, "hypotenuse 5-12-13");

    /* 39. quadratic_discriminant */
    assert_double_close(1.0, quadratic_discriminant(1.0, -3.0, 2.0), EPS, "disc (1, -3, 2)");
    assert_double_close(0.0, quadratic_discriminant(1.0, -2.0, 1.0), EPS, "disc (1, -2, 1)");

    /* 40. solve_linear ax + b = 0 */
    double x;
    assert(solve_linear(1.0, -5.0, &x) == 1);
    assert_double_close(5.0, x, EPS, "solve_linear solution");
    assert(solve_linear(0.0, 5.0, &x) == 0);

    /* 41. solve_quadratic ax^2 + bx + c = 0 */
    double x1, x2;
    /* 2 real roots: x^2 - 3x + 2 = 0 -> {1,2} */
    int roots = solve_quadratic(1.0, -3.0, 2.0, &x1, &x2);
    assert(roots == 2);
    /* order might be either, so sort for comparison */
    double r1 = fmin(x1, x2);
    double r2 = fmax(x1, x2);
    assert_double_close(1.0, r1, EPS, "solve_quadratic root 1");
    assert_double_close(2.0, r2, EPS, "solve_quadratic root 2");

    /* double root: x^2 - 2x + 1 = 0 -> {1} (1 solution) */
    roots = solve_quadratic(1.0, -2.0, 1.0, &x1, &x2);
    assert(roots == 1);
    assert_double_close(1.0, x1, EPS, "solve_quadratic double root");

    /* not quadratic, but linear: fallback */
    roots = solve_quadratic(0.0, 2.0, -4.0, &x1, &x2);
    assert(roots == 1);
    assert_double_close(2.0, x1, EPS, "solve_quadratic linear fallback");

    /* no real roots: x^2 + 1 = 0 */
    roots = solve_quadratic(1.0, 0.0, 1.0, &x1, &x2);
    assert(roots == 0);
}

/* ---------- 42–45 ---------- */

static void test_bit_operations(void) {
    /* 42. is_power_of_two */
    assert(!is_power_of_two(0));
    assert(is_power_of_two(1));
    assert(is_power_of_two(2));
    assert(is_power_of_two(4));
    assert(!is_power_of_two(3));
    assert(!is_power_of_two(5));

    /* 43. popcount32 */
    assert(popcount32(0u) == 0);
    assert(popcount32(1u) == 1);
    assert(popcount32(0xFFFFFFFFu) == 32);
    assert(popcount32(0b101010u) == 3);

    /* 44. rotate_left32 */
    uint32_t x = 0x12345678u;
    assert(rotate_left32(x, 0) == x);
    assert(rotate_left32(0x1u, 1) == 0x2u);
    assert(rotate_left32(0x80000000u, 1) == 0x1u);

    /* 45. rotate_right32 */
    assert(rotate_right32(x, 0) == x);
    assert(rotate_right32(0x2u, 1) == 0x1u);
    assert(rotate_right32(0x1u, 1) == 0x80000000u);
    /* rotating by more than 31 should wrap as n & 31; test with 4 specifically */
    assert(rotate_right32(0x10u, 4) == 0x1u);
}

/* ---------- 46–50 ---------- */

static void test_arrays_sorted_binary_median_sign(void) {
    /* 46. reverse_array_int */
    int arr[] = {1, 2, 3, 4, 5};
    reverse_array_int(arr, 5);
    assert(arr[0] == 5 && arr[1] == 4 && arr[2] == 3 && arr[3] == 2 && arr[4] == 1);

    int arr_empty[1];
    reverse_array_int(arr_empty, 0); /* should not crash */

    /* 47. is_sorted_ascending_int */
    int sorted[] = {1, 2, 2, 3, 4};
    int unsorted[] = {1, 3, 2, 4};
    assert(is_sorted_ascending_int(sorted, 5));
    assert(!is_sorted_ascending_int(unsorted, 4));
    assert(is_sorted_ascending_int(sorted, 0));  /* vacuously sorted */

    /* 48. binary_search_int */
    int data[] = {-5, -2, 0, 3, 7, 10};
    assert(binary_search_int(data, 6, -5) == 0);
    assert(binary_search_int(data, 6, 0) == 2);
    assert(binary_search_int(data, 6, 10) == 5);
    assert(binary_search_int(data, 6, 4) == -1);

    /* 49. median_of_three_int */
    assert(median_of_three_int(1, 2, 3) == 2);
    assert(median_of_three_int(3, 2, 1) == 2);
    assert(median_of_three_int(1, 3, 2) == 2);
    assert(median_of_three_int(5, 5, 7) == 5);
    assert(median_of_three_int(7, 5, 5) == 5);

    /* 50. sign_int */
    assert(sign_int(10) == 1);
    assert(sign_int(-10) == -1);
    assert(sign_int(0) == 0);
}

/* ---------- main ---------- */

int main(void) {
    test_add_sub_mul_div_mod_abs_min_max_clamp_factorial();
    test_fibonacci_power_prime_gcd_lcm();
    test_array_average_sum_min_max();
    test_dot_and_basic_matrices();
    test_matrix_multiply();
    test_small_dets_norm_distance_lerp();
    test_clamp_double_nearly_equal_deg_rad();
    test_hypotenuse_and_equations();
    test_bit_operations();
    test_arrays_sorted_binary_median_sign();

    if(test_failures > 0) {
        printf("%d tests failed.\n", test_failures);
    } else {
        printf("All tests passed!\n");
    }
    return 0;
}
