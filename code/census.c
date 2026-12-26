// census.c -- exact census of integers represented as prod(a_i) - sum(a_i),
// a_i >= 2, for fixed k = 3 or 4 (Erdos problem #493, stronger fixed-k reading).
//
// Method: enumerate 2 <= a_1 <= ... <= a_{k-1}; the value as a function of
// a_k >= a_{k-1} is an arithmetic progression
//     v(a_k) = a_k*(P-1) - S,  P = prod_{i<k} a_i, S = sum_{i<k} a_i,
// with first term v0 = a_{k-1}*(P-1) - S.  Every tuple with value <= X is
// enumerated exactly once up to ordering (sorting a tuple does not change
// its value), hence an integer in [0,X] is marked iff it is represented.
// Marking is done in cache-sized blocks of the value range (segmented),
// which does not change the set of marked values.
// Usage: ./census X K exceptions_file
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>

typedef struct { int64_t step, v0; } AP;
static AP *aps = NULL; static size_t naps = 0, cap = 0;
static void push(int64_t step, int64_t v0) {
    if (naps == cap) { cap = cap ? 2*cap : 4096; aps = realloc(aps, cap*sizeof(AP)); }
    aps[naps].step = step; aps[naps].v0 = v0; naps++;
}

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: census X K outfile\n"); return 2; }
    int64_t X = atoll(argv[1]);
    int K = atoi(argv[2]);
    if (K != 3 && K != 4) { fprintf(stderr, "K must be 3 or 4\n"); return 2; }
    clock_t t0 = clock();
    if (K == 3) {
        for (int64_t a = 2; a*a*a - 3*a <= X; a++)
            for (int64_t b = a; b*(a*b - 1) - (a + b) <= X; b++)
                push(a*b - 1, b*(a*b - 1) - (a + b));
    } else {
        for (int64_t a = 2; a*a*a*a - 4*a <= X; a++)
            for (int64_t b = a; a*b*b*b - (a + 3*b) <= X; b++)
                for (int64_t c = b; c*(a*b*c - 1) - (a + b + c) <= X; c++)
                    push(a*b*c - 1, c*(a*b*c - 1) - (a + b + c));
    }
    FILE *f = fopen(argv[3], "w");
    if (!f) { perror("fopen"); return 1; }
    const int64_t BLOCK = 1 << 24;
    unsigned char *rep = malloc(BLOCK);
    int64_t tuples = 0, exc = 0, largest = -1;
    int64_t bounds[] = {10,100,1000,10000,100000,1000000,10000000,100000000,1000000000};
    int64_t exc_at[9] = {0}, largest_at[9];
    for (int i = 0; i < 9; i++) largest_at[i] = -1;
    for (int64_t lo = 0; lo <= X; lo += BLOCK) {
        int64_t hi = lo + BLOCK - 1; if (hi > X) hi = X;
        for (int64_t i = 0; i <= hi - lo; i++) rep[i] = 0;
        for (size_t j = 0; j < naps; j++) {
            int64_t step = aps[j].step, v = aps[j].v0;
            if (v > hi) continue;
            if (v < lo) v += ((lo - v + step - 1) / step) * step;
            for (; v <= hi; v += step) { if (v >= 0) rep[v - lo] = 1; tuples++; }
        }
        for (int64_t v = lo; v <= hi; v++) {
            if (!rep[v - lo]) {
                exc++; largest = v;
                fprintf(f, "%lld\n", (long long)v);
                for (int i = 0; i < 9; i++)
                    if (v <= bounds[i]) { exc_at[i]++; largest_at[i] = v; }
            }
        }
    }
    fclose(f);
    double dt = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("K=%d X=%lld progressions=%zu marks=%lld cpu_seconds=%.2f exceptions=%lld largest_exception=%lld\n",
           K, (long long)X, naps, (long long)tuples, dt, (long long)exc, (long long)largest);
    for (int i = 0; i < 9; i++)
        if (bounds[i] <= X)
            printf("  <= %lld: exceptions=%lld largest=%lld\n",
                   (long long)bounds[i], (long long)exc_at[i], (long long)largest_at[i]);
    return 0;
}
