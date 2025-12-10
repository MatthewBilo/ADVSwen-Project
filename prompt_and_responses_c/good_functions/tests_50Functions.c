/* 50Functions_test.c */

#include <assert.h>
#include <math.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

/* Include the implementation or, preferably, a header that declares them. */
#include "50Functions.h"

/* Helper for comparing doubles */
static void assert_double_equal(double a, double b, double eps, const char *msg) {
    double diff = a - b;
    if (diff < 0.0) diff = -diff;
    if (diff > eps) {
        printf("Double assert failed: %s (%.17g != %.17g, diff=%.17g, eps=%.17g)\n",
               msg, a, b, diff, eps);
        assert(0);
    }
}

/* ========== Tests ========== */

static void test_basic_int_ops(void) {
    /* 1. add_int */
    assert(add_int(2, 3) == 5);
    assert(add_int(-2, 3) == 1);

    /* 2. sub_int */
    assert(sub_int(5, 3) == 2);
    assert(sub_int(3, 5) == -2);

    /* 3. mul_int */
    assert(mul_int(4, 5) == 20);
    assert(mul_int(-4, 5) == -20);
    assert(mul_int(0, 5) == 0);

    /* 4. div_int_safe */
    assert(div_int_safe(10, 2) == 5);
    assert(div_int_safe(10, 3) == 3); /* integer division */
    assert(div_int_safe(10, 0) == 0);

    /* 5. mod_int_safe */
    assert(mod_int_safe(10, 3) == 1);
    assert(mod_int_safe(10, 0) == 0);

    /* 6. abs_int */
    assert(abs_int(5) == 5);
    assert(abs_int(-5) == 5);
    assert(abs_int(0) == 0);

    /* 7. max_int */
    assert(max_int(1, 2) == 2);
    assert(max_int(2, 1) == 2);
    assert(max_int(-1, -2) == -1);

    /* 8. min_int */
    assert(min_int(1, 2) == 1);
    assert(min_int(2, 1) == 1);
    assert(min_int(-1, -2) == -2);

    /* 9. clamp_int */
    assert(clamp_int(5, 0, 10) == 5);
    assert(clamp_int(-1, 0, 10) == 0);
    assert(clamp_int(11, 0, 10) == 10);

    /* 10. factorial_int */
    assert(factorial_int(-1) == 0);
    assert(factorial_int(0) == 1);
    assert(factorial_int(1) == 1);
    assert(factorial_int(5) == 120);

    /* 11. fibonacci_int */
    assert(fibonacci_int(-1) == -1);
    assert(fibonacci_int(0) == 0);
    assert(fibonacci_int(1) == 1);
    assert(fibonacci_int(2) == 1);
    assert(fibonacci_int(5) == 5);
    assert(fibonacci_int(10) == 55);

    /* 12. power_int */
    assert(power_int(2, 0) == 1);
    assert(power_int(2, 3) == 8);
    assert(power_int(-2, 3) == -8);
    assert(power_int(2, -1) == 0);
}

static void test_number_theory(void) {
    /* 13. is_prime_int */
    assert(!is_prime_int(0));
    assert(!is_prime_int(1));
    assert(is_prime_int(2));
    assert(is_prime_int(3));
    assert(!is_prime_int(4));
    assert(is_prime_int(29));
    assert(!is_prime_int(30));

    /* 14. gcd_int */
    assert(gcd_int(0, 0) == 0);
    assert(gcd_int(0, 5) == 5);
    assert(gcd_int(5, 0) == 5);
    assert(gcd_int(54, 24) == 6);
    assert(gcd_int(-54, 24) == 6);
    assert(gcd_int(54, -24) == 6);

    /* 15. lcm_int */
    assert(lcm_int(0, 5) == 0);
    assert(lcm_int(5, 0) == 0);
    assert(lcm_int(4, 6) == 12);
    assert(lcm_int(-4, 6) == -12); /* sign is not normalized; we just test math */
}

static void test_int_arrays(void) {
    int arr1[] = {1, 2, 3, 4};
    int arr2[] = {-5, 0, 5};

    /* 16. average_array_int */
    assert_double_equal(average_array_int(arr1, 4), 2.5, 1e-12, "avg arr1");
    assert_double_equal(average_array_int(arr2, 3), 0.0, 1e-12, "avg arr2");
    assert_double_equal(average_array_int(arr1, 0), 0.0, 1e-12, "avg n<=0");

    /* 17. sum_array_int */
    assert(sum_array_int(arr1, 4) == 10);
    assert(sum_array_int(arr2, 3) == 0);

    /* 18. max_array_int */
    assert(max_array_int(arr1, 4) == 4);
    assert(max_array_int(arr2, 3) == 5);
    assert(max_array_int(arr1, 0) == 0);

    /* 19. min_array_int */
    assert(min_array_int(arr1, 4) == 1);
    assert(min_array_int(arr2, 3) == -5);
    assert(min_array_int(arr1, 0) == 0);
}

static void test_vector_and_matrices(void) {
    /* 20. dot_product */
    double va[] = {1.0, 2.0, 3.0};
    double vb[] = {4.0, 5.0, 6.0};
    assert_double_equal(dot_product(va, vb, 3), 32.0, 1e-12, "dot_product");
    assert_double_equal(dot_product(va, vb, 0), 0.0, 1e-12, "dot n<=0");

    /* 21/22/23. matrix_add/sub/scalar_mul */
    double A[4] = {1, 2,
                   3, 4};
    double B[4] = {5, 6,
                   7, 8};
    double C[4];
    double D[4];

    matrix_add(A, B, C, 2, 2);
    assert_double_equal(C[0], 6.0, 1e-12, "mat_add C0");
    assert_double_equal(C[3], 12.0, 1e-12, "mat_add C3");

    matrix_sub(B, A, C, 2, 2);
    assert_double_equal(C[0], 4.0, 1e-12, "mat_sub C0");
    assert_double_equal(C[3], 4.0, 1e-12, "mat_sub C3");

    matrix_scalar_mul(A, 2.0, C, 2, 2);
    assert_double_equal(C[0], 2.0, 1e-12, "mat_scalar C0");
    assert_double_equal(C[3], 8.0, 1e-12, "mat_scalar C3");

    /* 24. matrix_trace */
    assert_double_equal(matrix_trace(A, 2), 1.0 + 4.0, 1e-12, "trace A");

    /* 25. matrix_equal */
    double E[4] = {1.0 + 1e-7, 2.0,
                   3.0, 4.0};
    assert(matrix_equal(A, A, 2, 2, 1e-12));
    assert(!matrix_equal(A, B, 2, 2, 1e-12));
    assert(matrix_equal(A, E, 2, 2, 1e-6));
    assert(!matrix_equal(A, E, 2, 2, 1e-9));

    /* 26. matrix_multiply */
    /* A (2x2) * B (2x2) */
    matrix_multiply(A, B, C, 2, 2, 2);
    /* result should be:
       [1*5 + 2*7, 1*6 + 2*8] = [19, 22]
       [3*5 + 4*7, 3*6 + 4*8] = [43, 50] */
    assert_double_equal(C[0], 19.0, 1e-12, "mat_mul C0");
    assert_double_equal(C[1], 22.0, 1e-12, "mat_mul C1");
    assert_double_equal(C[2], 43.0, 1e-12, "mat_mul C2");
    assert_double_equal(C[3], 50.0, 1e-12, "mat_mul C3");

    /* 27. transpose_square */
    double F[4];
    transpose_square(A, F, 2);
    /* A = [1 2; 3 4] -> F = [1 3; 2 4] */
    assert_double_equal(F[0], 1.0, 1e-12, "transpose F0");
    assert_double_equal(F[1], 3.0, 1e-12, "transpose F1");
    assert_double_equal(F[2], 2.0, 1e-12, "transpose F2");
    assert_double_equal(F[3], 4.0, 1e-12, "transpose F3");

    /* 28. det2x2 */
    /* A = [1 2; 3 4] det = 1*4 - 2*3 = -2 */
    assert_double_equal(det2x2(A), -2.0, 1e-12, "det2x2");

    /* 29. det3x3 */
    double G[9] = {
        1, 2, 3,
        0, 1, 4,
        5, 6, 0
    };
    /* hand-computed det = 1*(1*0 - 4*6) - 2*(0*0 - 4*5) + 3*(0*6 - 1*5)
                         = 1*(-24) - 2*(-20) + 3*(-5)
                         = -24 + 40 - 15 = 1 */
    assert_double_equal(det3x3(G), 1.0, 1e-12, "det3x3");
}

static void test_geometry_and_trig(void) {
    /* 30. vector_norm2 */
    double v[3] = {3.0, 4.0, 12.0};
    assert_double_equal(vector_norm2(v, 3), 13.0, 1e-12, "norm2");
    assert_double_equal(vector_norm2(v, 0), 0.0, 1e-12, "norm2 n<=0");

    /* 31. distance2d */
    assert_double_equal(distance2d(0.0, 0.0, 3.0, 4.0), 5.0, 1e-12, "dist2d");

    /* 32. distance3d */
    assert_double_equal(distance3d(0.0, 0.0, 0.0,
                                   1.0, 2.0, 2.0),
                        3.0, 1e-12, "dist3d");

    /* 33. lerp */
    assert_double_equal(lerp(0.0, 10.0, 0.0), 0.0, 1e-12, "lerp t=0");
    assert_double_equal(lerp(0.0, 10.0, 1.0), 10.0, 1e-12, "lerp t=1");
    assert_double_equal(lerp(0.0, 10.0, 0.5), 5.0, 1e-12, "lerp t=0.5");

    /* 34. clamp_double */
    assert_double_equal(clamp_double(0.5, 0.0, 1.0), 0.5, 1e-12, "clamp mid");
    assert_double_equal(clamp_double(-0.5, 0.0, 1.0), 0.0, 1e-12, "clamp low");
    assert_double_equal(clamp_double(1.5, 0.0, 1.0), 1.0, 1e-12, "clamp high");

    /* 35. nearly_equal_double */
    assert(nearly_equal_double(1.0, 1.0 + 1e-9, 1e-8));
    assert(!nearly_equal_double(1.0, 1.0 + 1e-5, 1e-6));

    /* 36/37. deg2rad / rad2deg */
    double pi = 3.14159265358979323846;
    assert_double_equal(deg2rad(180.0), pi, 1e-12, "deg2rad 180");
    assert_double_equal(rad2deg(pi), 180.0, 1e-12, "rad2deg pi");

    /* 38. hypotenuse */
    assert_double_equal(hypotenuse(3.0, 4.0), 5.0, 1e-12, "hypotenuse");

    /* 39. quadratic_discriminant */
    assert_double_equal(quadratic_discriminant(1.0, 2.0, 1.0), 0.0, 1e-12, "disc 0");
    assert_double_equal(quadratic_discriminant(1.0, 0.0, -1.0), 4.0, 1e-12, "disc 4");
}

static void test_equations(void) {
    /* 40. solve_linear */
    double x;
    assert(solve_linear(2.0, -4.0, &x) == 1);
    assert_double_equal(x, 2.0, 1e-12, "solve_linear");
    assert(solve_linear(0.0, 1.0, &x) == 0);

    /* 41. solve_quadratic */
    double x1, x2;
    /* x^2 - 5x + 6 = 0 => roots 2 and 3 */
    int roots = solve_quadratic(1.0, -5.0, 6.0, &x1, &x2);
    assert(roots == 2);
    assert_double_equal(x1 * x2, 6.0, 1e-12, "quad roots product");
    assert_double_equal(x1 + x2, 5.0, 1e-12, "quad roots sum");

    /* disc = 0: x^2 - 2x + 1 = 0 => root 1 */
    roots = solve_quadratic(1.0, -2.0, 1.0, &x1, &x2);
    assert(roots == 1);
    assert_double_equal(x1, 1.0, 1e-12, "quad single root");

    /* disc < 0 */
    roots = solve_quadratic(1.0, 0.0, 1.0, &x1, &x2);
    assert(roots == 0);

    /* a == 0 -> linear: 0*x^2 + 2x + 4 = 0 => x = -2 */
    roots = solve_quadratic(0.0, 2.0, 4.0, &x1, &x2);
    assert(roots == 1);
    assert_double_equal(x1, -2.0, 1e-12, "quad fallback linear");
}

static void test_bit_ops(void) {
    /* 42. is_power_of_two */
    assert(!is_power_of_two(0));
    assert(is_power_of_two(1));
    assert(is_power_of_two(2));
    assert(is_power_of_two(1024));
    assert(!is_power_of_two(3));
    assert(!is_power_of_two(1023));

    /* 43. popcount32 */
    assert(popcount32(0u) == 0);
    assert(popcount32(1u) == 1);
    assert(popcount32(0xFFFFFFFFu) == 32);
    assert(popcount32(0xF0F0F0F0u) == 16);

    /* 44/45. rotate_left32 / rotate_right32 */
    uint32_t x = 0x80000001u;
    /* rotate left by 1: 0x00000003 */
    assert(rotate_left32(x, 1) == 0x00000003u);
    /* rotate right by 1: 0xC0000000 */
    assert(rotate_right32(x, 1) == 0xC0000000u);

    /* rotation by 32 or 0 should be identity */
    assert(rotate_left32(x, 32) == x);
    assert(rotate_right32(x, 32) == x);
}

static void test_array_algorithms(void) {
    /* 46. reverse_array_int */
    int arr[] = {1, 2, 3, 4, 5};
    reverse_array_int(arr, 5);
    assert(arr[0] == 5);
    assert(arr[1] == 4);
    assert(arr[2] == 3);
    assert(arr[3] == 2);
    assert(arr[4] == 1);

    int empty[1];
    reverse_array_int(empty, 0); /* should not crash */

    /* 47. is_sorted_ascending_int */
    int sorted[] = {1, 2, 2, 3, 4};
    int unsorted[] = {1, 3, 2};
    assert(is_sorted_ascending_int(sorted, 5));
    assert(!is_sorted_ascending_int(unsorted, 3));
    assert(is_sorted_ascending_int(sorted, 0)); /* vacuously true */

    /* 48. binary_search_int */
    int bs_arr[] = {1, 3, 5, 7, 9};
    assert(binary_search_int(bs_arr, 5, 1) == 0);
    assert(binary_search_int(bs_arr, 5, 5) == 2);
    assert(binary_search_int(bs_arr, 5, 9) == 4);
    assert(binary_search_int(bs_arr, 5, 2) == -1);
    assert(binary_search_int(bs_arr, 0, 1) == -1);
}

static void test_misc_ints(void) {
    /* 49. median_of_three_int */
    assert(median_of_three_int(1, 2, 3) == 2);
    assert(median_of_three_int(3, 2, 1) == 2);
    assert(median_of_three_int(2, 1, 3) == 2);
    assert(median_of_three_int(2, 3, 1) == 2);
    assert(median_of_three_int(1, 3, 2) == 2);
    assert(median_of_three_int(3, 1, 2) == 2);
    /* handle equal elements */
    assert(median_of_three_int(2, 2, 3) == 2);
    assert(median_of_three_int(2, 3, 2) == 2);
    assert(median_of_three_int(3, 2, 2) == 2);

    /* 50. sign_int */
    assert(sign_int(10) == 1);
    assert(sign_int(-10) == -1);
    assert(sign_int(0) == 0);
}

int main(void) {
    test_basic_int_ops();
    test_number_theory();
    test_int_arrays();
    test_vector_and_matrices();
    test_geometry_and_trig();
    test_equations();
    test_bit_ops();
    test_array_algorithms();
    test_misc_ints();

    printf("All tests passed.\n");
    return 0;
}
