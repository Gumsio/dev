#include <stdio.h>

int main() {
	float r;
	scanf ("%f", &r);
	float v = (4.0 / 3.0) * 3.14 * r * r * r;
	printf ("Volume of a sphere of radius %.1f is equal to: %.1f\n", r, v);
	return 0;
}
