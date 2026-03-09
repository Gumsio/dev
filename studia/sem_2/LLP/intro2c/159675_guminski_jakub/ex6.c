#include <stdio.h>

int main() {
	float meters;
	scanf("%f", &meters);
	float miles = (meters / 1000.0) * 0.621371;
	printf ("Distance in miles = %.2f\n", miles);
	return 0;
}
