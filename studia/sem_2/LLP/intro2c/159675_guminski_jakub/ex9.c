#include <stdio.h>

int main() {
	printf("How many books do you want to order?: ");
	int n;
	float price;
	scanf("%d", &n);
	int box = (n+9) / 10;

	if (n <= 5) {
		price = n * 50;
	}
	else {
		price = 250 + (n-5) * 40;
	}
	if (n >= 30) {
		price = price * 0.9;
	}
	if (box >= 3) {
		price += 45;
	}
	else {
		price += box * 15;
	}
	printf("Total cost for %d books is %.2f zl", n, price);
	return 0;
}
