%{
#include <stdio.h>
#include <string.h>

typedef struct {
    char token[50];
    char lexema[100];
    int linea;
} TokenInfo;

TokenInfo tokens[1000];
int token_count = 0;
int linea_actual = 1;

void agregar_token(const char* tipo, const char* lexema) {
    strcpy(tokens[token_count].token, tipo);
    strcpy(tokens[token_count].lexema, lexema);
    tokens[token_count].linea = linea_actual;
    token_count++;
}
%}

DIGITO      [0-9]
LETRA       [a-zA-Z]
ID          {LETRA}({LETRA}|{DIGITO}|_)*
NUMERO      {DIGITO}+
DECIMAL     {DIGITO}+\.{DIGITO}+
CADENA      \"([^\"\n]|\\\")*\"



%%

"int"           { agregar_token("PALABRA_RESERVADA", yytext); }
"float"         { agregar_token("PALABRA_RESERVADA", yytext); }
"if"            { agregar_token("PALABRA_RESERVADA", yytext); }
"else"          { agregar_token("PALABRA_RESERVADA", yytext); }
"while"         { agregar_token("PALABRA_RESERVADA", yytext); }
"return"        { agregar_token("PALABRA_RESERVADA", yytext); }

{ID}            { agregar_token("IDENTIFICADOR", yytext); }
{DECIMAL}       { agregar_token("NUMERO_DECIMAL", yytext); }
{NUMERO}        { agregar_token("NUMERO_ENTERO", yytext); }
{CADENA}        { agregar_token("CADENA", yytext); }

"+"             { agregar_token("OPERADOR_SUMA", yytext); }
"-"             { agregar_token("OPERADOR_RESTA", yytext); }
"*"             { agregar_token("OPERADOR_MULT", yytext); }
"/"             { agregar_token("OPERADOR_DIV", yytext); }
"="             { agregar_token("ASIGNACION", yytext); }
"=="            { agregar_token("COMPARACION", yytext); }
"!="            { agregar_token("COMPARACION", yytext); }
"<"             { agregar_token("COMPARACION", yytext); }
">"             { agregar_token("COMPARACION", yytext); }

"("             { agregar_token("PARENTESIS_IZQ", yytext); }
")"             { agregar_token("PARENTESIS_DER", yytext); }
"{"             { agregar_token("LLAVE_IZQ", yytext); }
"}"             { agregar_token("LLAVE_DER", yytext); }
";"             { agregar_token("PUNTO_COMA", yytext); }
","             { agregar_token("COMA", yytext); }

[ \t]+          { /* ignorar espacios */ }
\n              { linea_actual++; }

.               { agregar_token("ERROR", yytext); }

%%

int yywrap() {
    return 1;
}

/*
 * Este es un 'main' de prueba. El error original de 'WinMain'
 * apareció porque no tenías esta función.
 */
int main(int argc, char **argv) {
    // Llama al analizador léxico para que empiece a leer de la entrada estándar
    yylex();
    return 0;
}

void analizar_codigo(const char* codigo) {
    token_count = 0;
    linea_actual = 1;
    YY_BUFFER_STATE buffer = yy_scan_string(codigo);
    yylex();
    yy_delete_buffer(buffer);
}

void imprimir_tokens() {
    for(int i = 0; i < token_count; i++) {
        printf("%s|%s|%d\n", 
               tokens[i].token, 
               tokens[i].lexema, 
               tokens[i].linea);
    }
}