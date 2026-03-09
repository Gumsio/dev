#include <stdio.h>

#define IN 1	// character is part of a word
#define OUT 0	// characyer is not part of a word

// count lines, words and characters in inputed text
int main() {
	int c, nl = 1, nw = 0, nc = 0, state = OUT;
	while ((c = getchar()) != EOF) {
		nc++;
		if (c == '\n')
			nl++;
		if (c == ' ' || c == '\n' || c == '\t')
			state = OUT;
		else if (state == OUT) {
			nw++;
			state = IN;
		}
	}
	printf("\nnumber of lines: %d\nnumber of words: %d\nnumber of characters: %d\n", nl, nw, nc);
	return 0;	
} 