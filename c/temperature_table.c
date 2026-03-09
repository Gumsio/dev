#include <stdio.h>

/* print Fahrenheit-Celsius table
   for values 0F - 300F with step 20F */

int main()
{
	int fahr, cel;
	int lower = 0, upper = 300, step = 20;
	
	fahr = lower;
	printf("F       C\n");
	while (fahr <= upper) {
		cel = 5 * (fahr-32) / 9;
		printf("%d\t%d\n", fahr, cel);
		fahr = fahr + step;
	}	
}
