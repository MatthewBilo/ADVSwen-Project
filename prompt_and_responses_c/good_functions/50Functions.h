#ifndef FIFTY_FUNCTIONS_H
#define FIFTY_FUNCTIONS_H

#include <stdbool.h>
#include <stdint.h>

/* 1. Add two integers */
int add_int(int a, int b);

/* 2. Subtract two integers */
int sub_int(int a, int b);

/* 3. Multiply two integers */
int mul_int(int a, int b);

/* 4. Safe integer division: returns 0 if b == 0 */
int div_int_safe(int a, int b);

/* 5. Integer modulo: returns 0 if b == 0 */
int mod_int_safe(int a, int b);

/* 6. Absolute value of an integer */
int abs_int(int x);

/* 7. Maximum of two integers */
int max_int(int a, int b);

/* 8. Minimum of two integers */
int min_int(int a, int b);

/* 9. Clamp integer x to [min_val, max_val] */
int clamp_int(int x, int min_val, int max_val);

/* 10. Factorial (iterative); returns 0 for n < 0 */
long long factorial_int(int n);

/* 11. Fibonacci (iterative); returns -1 for n < 0 */
long long fibonacci_int(int n);

/* 12. Integer power: computes base^exp for exp >= 0 */
long long power_int(int base, int exp);

/* 13. Check if an integer is prime (simple O(sqrt(n)) test) */
bool is_prime_int(int n);

/* 14. Greatest common divisor (Euclidean algorithm) */
int gcd_int(int a, int b);

/* 15. Least common multiple; returns 0 if either is 0 */
int lcm_int(int a, int b);

/* 16. Average of an integer array; returns 0.0 if n <= 0 */
double average_array_int(const int *arr, int n);

/* 17. Sum of an integer array */
long long sum_array_int(const int *arr, int n);

/* 18. Maximum element of an integer array; returns 0 if n <= 0 */
int max_array_int(const int *arr, int n);

/* 19. Minimum element of an integer array; returns 0 if n <= 0 */
int min_array_int(const int *arr, int n);

/* 20. Dot product of two double vectors; returns 0.0 if n <= 0 */
double dot_product(const double *a, const double *b, int n);

/* 21. Matrix addition: C = A + B (all double, row-major) */
void matrix_add(const double *A, const double *B, double *C,
                int rows, int cols);

/* 22. Matrix subtraction: C = A - B */
void matrix_sub(const double *A, const double *B, double *C,
                int rows, int cols);

/* 23. Matrix scalar multiplication: B = s * A */
void matrix_scalar_mul(const double *A, double s, double *B,
                       int rows, int cols);

/* 24. Trace of a square matrix (sum of diagonal elements) */
double matrix_trace(const double *A, int n);

/* 25. Matrix equality check with tolerance */
bool matrix_equal(const double *A, const double *B,
                  int rows, int cols, double eps);

/* 26. Matrix multiplication: C = A * B (A: r1 x c1, B: c1 x c2) */
void matrix_multiply(const double *A, const double *B, double *C,
                     int r1, int c1, int c2);

/* 27. Transpose of a square matrix: B = A^T */
void transpose_square(const double *A, double *B, int n);

/* 28. Determinant of a 2x2 matrix */
double det2x2(const double *A);

/* 29. Determinant of a 3x3 matrix */
double det3x3(const double *A);

/* 30. Euclidean norm (L2) of a vector */
double vector_norm2(const double *v, int n);

/* 31. Distance between two points in 2D */
double distance2d(double x1, double y1, double x2, double y2);

/* 32. Distance between two points in 3D */
double distance3d(double x1, double y1, double z1,
                  double x2, double y2, double z2);

/* 33. Linear interpolation: (1 - t)*a + t*b */
double lerp(double a, double b, double t);

/* 34. Clamp double x to [min_val, max_val] */
double clamp_double(double x, double min_val, double max_val);

/* 35. Nearly-equal comparison for doubles */
bool nearly_equal_double(double a, double b, double eps);

/* 36. Degrees to radians */
double deg2rad(double deg);

/* 37. Radians to degrees */
double rad2deg(double rad);

/* 38. Hypotenuse using Pythagoras */
double hypotenuse(double a, double b);

/* 39. Quadratic discriminant: b^2 - 4ac */
double quadratic_discriminant(double a, double b, double c);

/* 40. Solve linear equation ax + b = 0; returns number of solutions (0 or 1) */
int solve_linear(double a, double b, double *x);

/* 41. Solve quadratic ax^2 + bx + c = 0; returns number of real roots (0, 1, 2) */
int solve_quadratic(double a, double b, double c,
                    double *x1, double *x2);

/* 42. Check if unsigned int is power of two (and non-zero) */
bool is_power_of_two(uint32_t x);

/* 43. Population count (number of set bits) in 32-bit integer */
int popcount32(uint32_t x);

/* 44. Rotate left (circular shift) 32-bit integer by n bits */
uint32_t rotate_left32(uint32_t x, unsigned int n);

/* 45. Rotate right (circular shift) 32-bit integer by n bits */
uint32_t rotate_right32(uint32_t x, unsigned int n);

/* 46. Reverse an integer array in-place */
void reverse_array_int(int *arr, int n);

/* 47. Check if an integer array is sorted in non-decreasing order */
bool is_sorted_ascending_int(const int *arr, int n);

/* 48. Binary search on sorted integer array.
   Returns index if found, -1 otherwise. */
int binary_search_int(const int *arr, int n, int target);

/* 49. Median of three integers */
int median_of_three_int(int a, int b, int c);

/* 50. Sign of an integer: -1, 0, or 1 */
int sign_int(int x);

#endif /* FIFTY_FUNCTIONS_H */
