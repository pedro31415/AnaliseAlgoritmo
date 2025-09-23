#include <stdio.h>


int main(){
    int n;
    int i = 3;

    printf("Digente um valor: ");
    scanf("%d", &n);

    int vet[n];

    if(vet[n] <= 2) {
        return 1;
    }


    while(i = 3) {
        vet[i] = vet[i - 1] + vet[i  - 2];
        printf(vet[i]);
    }

    printf("Valor: %d", vet[n]);

    return 0;
}