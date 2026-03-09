#include <stdio.h>

int is_power(int a, int b) {
	if(a == 1) {
		return 1;
	}
	if(a % b != 0) {
		return 0;
	}
	return is_power(a/b, b);
}

int main() {
	int a, b;
	scanf("%d %d", &a, &b);
	
	if(is_power(a, b)) {
		printf("%d is a power of %d", a, b);
	}
	else {
		printf("%d is not a power of %d", a, b);
	}
	return 0;
}
