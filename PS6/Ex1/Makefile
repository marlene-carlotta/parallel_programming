CFLAGS = -std=gnu11 -Wall -Werror -Wextra -fopenmp -O3

.PHONY: all
all: critical_rand_r atomic_rand_r reduction_rand_r

.PHONY: clean
clean:
	$(RM) critical_rand_r atomic_rand_r reduction_rand_r

critical: critical_rand_r.c

atomic: atomic_rand_r.c

reduction: reduction_rand_r.c