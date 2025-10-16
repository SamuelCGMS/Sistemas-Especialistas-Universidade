#include <stdio.h>
#include <conio.h>   // necessário para usar getch()
#include <stdlib.h>  // necessário para limpar a tela (CLS)
#include <locale.h>
#include <string.h>  // arquivo de cabeçalho para trabalhar com string

int main()
{
	char nome[100];
	printf ("Informe seu nome: ");
	scanf ("%s",nome); // não se usa o &
	printf ("Seu nome: %s\n",nome);
}