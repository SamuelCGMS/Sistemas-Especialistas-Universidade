#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

// Definindo estrutura para armazenar os detalhes da compra
struct DetalhesCompra {
    char dataHora[20];
    int codigoProduto;
    float valorProduto;
    float valorFrete;
    float valorTotal;
    char dataEntrega[20];
};

// Função para calcular o frete com base na região e peso
float calcularFrete(char regiao[], float peso) {
    float valorFretePadrao, valorFretePeso;

    if (strcmp(regiao, "Sul") == 0) {
        valorFretePadrao = 30.00;
        valorFretePeso = peso > 2.0 ? 50.00 : 0.00;
    } else if (strcmp(regiao, "Sudeste") == 0) {
        valorFretePadrao = 25.00;
        valorFretePeso = peso > 2.0 ? 45.00 : 0.00;
    } else if (strcmp(regiao, "Norte") == 0) {
        valorFretePadrao = 35.00;
        valorFretePeso = peso > 2.0 ? 55.00 : 0.00;
    } else if (strcmp(regiao, "Nordeste") == 0) {
        valorFretePadrao = 40.00;
        valorFretePeso = peso > 2.0 ? 60.00 : 0.00;
    } else {
        printf("Região inválida!\n");
        exit(1);
    }

    return valorFretePadrao + valorFretePeso;
}

// Função para gerar a data e hora atuais
void obterDataHoraAtual(char dataHora[]) {
    time_t t;
    struct tm* infoTempo;

    time(&t);
    infoTempo = localtime(&t);

    strftime(dataHora, 20, "%Y-%m-%d %H:%M:%S", infoTempo);
}

int main() {
    // Entradas do usuário
    char regiao[20];
    float peso, valorProduto;

    printf("Digite a região (Sul, Sudeste, Norte, Nordeste): ");
    scanf("%s", regiao);

    printf("Digite o peso do produto (em kg): ");
    scanf("%f", &peso);

    printf("Digite o valor do produto: ");
    scanf("%f", &valorProduto);

    // Calcular frete
    float valorFrete = calcularFrete(regiao, peso);

    // Calcular total da compra
    float valorTotal = valorProduto + valorFrete;

    // Criar estrutura com detalhes da compra
    struct DetalhesCompra compra;
    obterDataHoraAtual(compra.dataHora);
    compra.codigoProduto = 15637;  // Substitua pelo código real do produto
    compra.valorProduto = valorProduto;
    compra.valorFrete = valorFrete;
    compra.valorTotal = valorTotal;

    // Calcular data prevista de entrega (adiciona 5 dias à data atual)
    time_t t;
    struct tm* infoTempo;
    time(&t);
    t += 5 * 24 * 60 * 60;  // Adiciona 5 dias
    infoTempo = localtime(&t);
    strftime(compra.dataEntrega, 20, "%Y-%m-%d", infoTempo);

    // Exibir resumo da compra
    printf("\nResumo da Compra:\n");
    printf("Data e Hora da Compra: %s\n", compra.dataHora);
    printf("Código do Produto: %d\n", compra.codigoProduto);
    printf("Valor do Produto: R$ %.2f\n", compra.valorProduto);
    printf("Valor do Frete: R$ %.2f\n", compra.valorFrete);
    printf("Valor Total da Compra: R$ %.2f\n", compra.valorTotal);
    printf("Data Prevista de Entrega: %s\n", compra.dataEntrega);

    return 0;
}
