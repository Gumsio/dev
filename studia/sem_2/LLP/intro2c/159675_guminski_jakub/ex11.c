#include <stdio.h>
#include <string.h>

int main() {
	char string[101];
	scanf("%100s", string);
	int is_palindrome = 1;
	for(int i = 0; i < strlen(string) / 2; i++) {
		if(string[i] != string[strlen(string)-1-i]) {
			is_palindrome = 0;
			break;
		}
	}
	if(is_palindrome) {
		printf("Given string is a palindrome\n");
	}
	else {
		printf("Given string is not a palindrome\n");
	}
}
