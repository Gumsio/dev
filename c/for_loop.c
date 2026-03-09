#include <stdio.h>

#define UPPER 300	/* upper limit of table */
#define LOWER 0		/* lower limit of table */
#define STEP 20		/* difference between consecutive values in table */

/* print Fahrenheit-Celsius table*/

int main() {
	for (int fahr = LOWER; fahr <= UPPER; fahr += STEP)
		printf("%3d %6.1f\n", fahr, (5.0/9.0)*(fahr-32));
	return 0;
}
