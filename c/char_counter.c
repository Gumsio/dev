#include <stdio.h>

int main() {
	int nc = 0;
	while (getchar() != EOF) {
		nc++;
	}
	printf("\n%d\n", nc);
}
