#include <stdio.h>

int main() {
	int hours, minutes;
	scanf ("%d %d", &hours, &minutes);
	int total_seconds = (hours * 3600) + (minutes * 60);
	printf ("Total seconds = %d\n", total_seconds);
}
