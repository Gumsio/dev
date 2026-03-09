#include <stdio.h>

int main() {
	int hrs, mins;
	float km;
	scanf ("%d %d %f", &hrs, &mins, &km);
	float time_in_hours = hrs + (mins / 60.0);
	printf ("Average speed = %.2f km/h\n", km / time_in_hours);
	return 0;
}
