#include <stdio.h>
#include <string.h>

int main(int argc, char** argv) {
    if(argc != 2) {
        printf("You are a failure\n");
        return 1;
    }

    if(strcmp(argv[1], "cool") == 0) {
        printf("You are a cool dude\n");
        return 1;
    }

    printf("Well, good that you tried\n");
    return 0;
}
