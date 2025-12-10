#include <stdbool.h>
#include <stdint.h>
#include <math.h>

#include "50Functions.h"


/* 1. Add two integers */
int add_int(int a, int b) {
    return a + b;
}

/* 2. Subtract two integers */
int sub_int(int a, int b) {
    return a - b;
}

/* 3. Multiply two integers */
int mul_int(int a, int b) {
    return a * b;
}

/* 4. Safe integer division: returns 0 if b == 0 */
int div_int_safe(int a, int b) {
    if (b == 0) return 0;
    return a / b;
}

/* 5. Integer modulo: returns 0 if b == 0 */
int mod_int_safe(int a, int b) {
    if (b == 0) return 0;
    return a % b;
}

/* 6. Absolute value of an integer */
int abs_int(int x) {
    return x < 0 ? -x : x;
}

/* 7. Maximum of two integers */
int max_int(int a, int b) {
    return (a > b) ? a : b;
}

/* 8. Minimum of two integers */
int min_int(int a, int b) {
    return (a < b) ? a : b;
}

/* 9. Clamp integer x to [min_val, max_val] */
int clamp_int(int x, int min_val, int max_val) {
    if (x < min_val) return min_val;
    if (x > max_val) return max_val;
    return x;
}

/* 10. Factorial (iterative); returns 0 for n < 0 */
long long factorial_int(int n) {
    if (n < 0) return 0;
    long long result = 1;
    for (int i = 2; i <= n; ++i) {
        result *= i;
    }
    return result;
}

/* 11. Fibonacci (iterative); returns -1 for n < 0 */
long long fibonacci_int(int n) {
    if (n < 0) return -1;
    if (n == 0) return 0;
    if (n == 1) return 1;
    long long a = 0, b = 1;
    for (int i = 2; i <= n; ++i) {
        long long tmp = a + b;
        a = b;
        b = tmp;
    }
    return b;
}

/* 12. Integer power: computes base^exp for exp >= 0 */
long long power_int(int base, int exp) {
    if (exp < 0) return 0;
    long long result = 1;
    for (int i = 0; i < exp; ++i) {
        result *= base;
    }
    return result;
}

/* 13. Check if an integer is prime (simple O(sqrt(n)) test) */
bool is_prime_int(int n) {
    if (n <= 1) return false;
    if (n == 2) return true;
    if (n % 2 == 0) return false;
    for (int i = 3; i * i <= n; i += 2) {
        if (n % i == 0) return false;
    }
    return true;
}

/* 14. Greatest common divisor (Euclidean algorithm) */
int gcd_int(int a, int b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b != 0) {
        int t = b;
        b = a % b;
        a = t;
    }
    return a;
}

/* 15. Least common multiple; returns 0 if either is 0 */
int lcm_int(int a, int b) {
    if (a == 0 || b == 0) return 0;
    int g = gcd_int(a, b);
    return (a / g) * b;
}

/* 16. Average of an integer array; returns 0.0 if n <= 0 */
double average_array_int(const int *arr, int n) {
    if (n <= 0) return 0.0;
    long long sum = 0;
    for (int i = 0; i < n; ++i) {
        sum += arr[i];
    }
    return (double)sum / (double)n;
}

/* 17. Sum of an integer array */
long long sum_array_int(const int *arr, int n) {
    long long sum = 0;
    for (int i = 0; i < n; ++i) {
        sum += arr[i];
    }
    return sum;
}

/* 18. Maximum element of an integer array; returns 0 if n <= 0 */
int max_array_int(const int *arr, int n) {
    if (n <= 0) return 0;
    int max_val = arr[0];
    for (int i = 1; i < n; ++i) {
        if (arr[i] > max_val) max_val = arr[i];
    }
    return max_val;
}

/* 19. Minimum element of an integer array; returns 0 if n <= 0 */
int min_array_int(const int *arr, int n) {
    if (n <= 0) return 0;
    int min_val = arr[0];
    for (int i = 1; i < n; ++i) {
        if (arr[i] < min_val) min_val = arr[i];
    }
    return min_val;
}

/* 20. Dot product of two double vectors; returns 0.0 if n <= 0 */
double dot_product(const double *a, const double *b, int n) {
    if (n <= 0) return 0.0;
    double sum = 0.0;
    for (int i = 0; i < n; ++i) {
        sum += a[i] * b[i];
    }
    return sum;
}

/* Helper: index into row-major matrix */
static inline int mat_index(int row, int col, int cols) {
    return row * cols + col;
}

/* 21. Matrix addition: C = A + B (all double, row-major) */
void matrix_add(const double *A, const double *B, double *C,
                int rows, int cols) {
    int n = rows * cols;
    for (int i = 0; i < n; ++i) {
        C[i] = A[i] + B[i];
    }
}

/* 22. Matrix subtraction: C = A - B */
void matrix_sub(const double *A, const double *B, double *C,
                int rows, int cols) {
    int n = rows * cols;
    for (int i = 0; i < n; ++i) {
        C[i] = A[i] - B[i];
    }
}

/* 23. Matrix scalar multiplication: B = s * A */
void matrix_scalar_mul(const double *A, double s, double *B,
                       int rows, int cols) {
    int n = rows * cols;
    for (int i = 0; i < n; ++i) {
        B[i] = s * A[i];
    }
}

/* 24. Trace of a square matrix (sum of diagonal elements) */
double matrix_trace(const double *A, int n) {
    double sum = 0.0;
    for (int i = 0; i < n; ++i) {
        sum += A[mat_index(i, i, n)];
    }
    return sum;
}

/* 25. Matrix equality check with tolerance */
bool matrix_equal(const double *A, const double *B,
                  int rows, int cols, double eps) {
    int n = rows * cols;
    for (int i = 0; i < n; ++i) {
        double diff = A[i] - B[i];
        if (diff < 0.0) diff = -diff;
        if (diff > eps) return false;
    }
    return true;
}

/* 26. Matrix multiplication: C = A * B (A: r1 x c1, B: c1 x c2) */
void matrix_multiply(const double *A, const double *B, double *C,
                     int r1, int c1, int c2) {
    for (int i = 0; i < r1; ++i) {
        for (int j = 0; j < c2; ++j) {
            double sum = 0.0;
            for (int k = 0; k < c1; ++k) {
                sum += A[mat_index(i, k, c1)] * B[mat_index(k, j, c2)];
            }
            C[mat_index(i, j, c2)] = sum;
        }
    }
}

/* 27. Transpose of a square matrix: B = A^T */
void transpose_square(const double *A, double *B, int n) {
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < n; ++j) {
            B[mat_index(j, i, n)] = A[mat_index(i, j, n)];
        }
    }
}

/* 28. Determinant of a 2x2 matrix */
double det2x2(const double *A) {
    return A[0] * A[3] - A[1] * A[2];
}

/* 29. Determinant of a 3x3 matrix */
double det3x3(const double *A) {
    double a = A[0], b = A[1], c = A[2];
    double d = A[3], e = A[4], f = A[5];
    double g = A[6], h = A[7], i = A[8];
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g);
}

/* 30. Euclidean norm (L2) of a vector */
double vector_norm2(const double *v, int n) {
    double sum = 0.0;
    for (int i = 0; i < n; ++i) {
        sum += v[i] * v[i];
    }
    return sqrt(sum);
}

/* 31. Distance between two points in 2D */
double distance2d(double x1, double y1, double x2, double y2) {
    double dx = x2 - x1;
    double dy = y2 - y1;
    return sqrt(dx * dx + dy * dy);
}

/* 32. Distance between two points in 3D */
double distance3d(double x1, double y1, double z1,
                  double x2, double y2, double z2) {
    double dx = x2 - x1;
    double dy = y2 - y1;
    double dz = z2 - z1;
    return sqrt(dx * dx + dy * dy + dz * dz);
}

/* 33. Linear interpolation: (1 - t)*a + t*b */
double lerp(double a, double b, double t) {
    return a + t * (b - a);
}

/* 34. Clamp double x to [min_val, max_val] */
double clamp_double(double x, double min_val, double max_val) {
    if (x < min_val) return min_val;
    if (x > max_val) return max_val;
    return x;
}

/* 35. Nearly-equal comparison for doubles */
bool nearly_equal_double(double a, double b, double eps) {
    double diff = a - b;
    if (diff < 0.0) diff = -diff;
    return diff <= eps;
}

/* 36. Degrees to radians */
double deg2rad(double deg) {
    return deg * (3.14159265358979323846 / 180.0);
}

/* 37. Radians to degrees */
double rad2deg(double rad) {
    return rad * (180.0 / 3.14159265358979323846);
}

/* 38. Hypotenuse using Pythagoras */
double hypotenuse(double a, double b) {
    return sqrt(a * a + b * b);
}

/* 39. Quadratic discriminant: b^2 - 4ac */
double quadratic_discriminant(double a, double b, double c) {
    return b * b - 4.0 * a * c;
}

/* 40. Solve linear equation ax + b = 0; returns number of solutions (0 or 1) */
int solve_linear(double a, double b, double *x) {
    if (a == 0.0) return 0;
    *x = -b / a;
    return 1;
}

/* 41. Solve quadratic ax^2 + bx + c = 0; returns number of real roots (0, 1, 2) */
int solve_quadratic(double a, double b, double c,
                    double *x1, double *x2) {
    if (a == 0.0) {
        /* Fallback to linear */
        return solve_linear(b, c, x1);
    }
    double disc = quadratic_discriminant(a, b, c);
    if (disc < 0.0) {
        return 0;
    } else if (disc == 0.0) {
        *x1 = -b / (2.0 * a);
        return 1;
    } else {
        double root_disc = sqrt(disc);
        *x1 = (-b - root_disc) / (2.0 * a);
        *x2 = (-b + root_disc) / (2.0 * a);
        return 2;
    }
}

/* 42. Check if unsigned int is power of two (and non-zero) */
bool is_power_of_two(uint32_t x) {
    return x != 0 && (x & (x - 1)) == 0;
}

/* 43. Population count (number of set bits) in 32-bit integer */
int popcount32(uint32_t x) {
    int count = 0;
    while (x != 0) {
        x &= (x - 1);
        ++count;
    }
    return count;
}

/* 44. Rotate left (circular shift) 32-bit integer by n bits */
uint32_t rotate_left32(uint32_t x, unsigned int n) {
    n &= 31;
    return (x << n) | (x >> (32 - n));
}

/* 45. Rotate right (circular shift) 32-bit integer by n bits */
uint32_t rotate_right32(uint32_t x, unsigned int n) {
    n &= 31;
    return (x >> n) | (x << (32 - n));
}

/* 46. Reverse an integer array in-place */
void reverse_array_int(int *arr, int n) {
    int i = 0;
    int j = n - 1;
    while (i < j) {
        int tmp = arr[i];
        arr[i] = arr[j];
        arr[j] = tmp;
        ++i;
        --j;
    }
}

/* 47. Check if an integer array is sorted in non-decreasing order */
bool is_sorted_ascending_int(const int *arr, int n) {
    for (int i = 1; i < n; ++i) {
        if (arr[i] < arr[i - 1]) return false;
    }
    return true;
}

/* 48. Binary search on sorted integer array.
   Returns index if found, -1 otherwise. */
int binary_search_int(const int *arr, int n, int target) {
    int left = 0;
    int right = n - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (arr[mid] == target) return mid;
        else if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}

/* 49. Median of three integers */
int median_of_three_int(int a, int b, int c) {
    if ((a >= b && a <= c) || (a <= b && a >= c)) return a;
    if ((b >= a && b <= c) || (b <= a && b >= c)) return b;
    return c;
}

/* 50. Sign of an integer: -1, 0, or 1 */
int sign_int(int x) {
    if (x > 0) return 1;
    if (x < 0) return -1;
    return 0;
}
