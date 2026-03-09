#include <stdio.h>

int main() {
	int c;
	while (1) {
		if ((c = getchar()) == EOF)
			break;
	}
	putchar(c);
}
