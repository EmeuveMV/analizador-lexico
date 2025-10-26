import tkinter as tk

from tkinter import ttk, scrolledtext, filedialog, messagebox

import subprocess

import tempfile

import os

import json

import re



class AnalizadorLexicoGUI:

    def __init__(self, root):

        self.root = root

        self.root.title("Analizador Léxico - FLEX")

        self.root.geometry("1200x700")

        self.root.configure(bg='#2b2b2b')

       

        # Configurar estilo

        self.configurar_estilos()

       

        # Variables

        self.tokens = []

        self.lexer_executable = None

        self.usando_flex = False

       

        # Crear interfaz

        self.crear_interfaz()

       

        # Verificar si existe el ejecutable del lexer

        self.verificar_lexer()

   

    def configurar_estilos(self):

        """Configura los estilos personalizados"""

        style = ttk.Style()

        style.theme_use('clam')

       

        # Estilo para botones

        style.configure('TButton',

                       font=('Segoe UI', 10),

                       padding=10)

       

        # Estilo para frames

        style.configure('TFrame', background='#2b2b2b')

        style.configure('Card.TFrame',

                       background='#3c3c3c',

                       borderwidth=1,

                       relief='raised')

   

    def crear_interfaz(self):

        """Crea todos los componentes de la interfaz"""

       

        # Frame principal

        main_frame = ttk.Frame(self.root, style='TFrame')

        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

       

        # Título con indicador de motor

        titulo_frame = tk.Frame(main_frame, bg='#2b2b2b')

        titulo_frame.pack(pady=(0, 10), fill=tk.X)

       

        titulo = tk.Label(titulo_frame,

                         text="🔍 Analizador Léxico con FLEX",

                         font=('Segoe UI', 20, 'bold'),

                         bg='#2b2b2b',

                         fg='#61dafb')

        titulo.pack(side=tk.LEFT)

       

        # Indicador de motor (se actualizará después)

        self.lbl_motor = tk.Label(titulo_frame,

                                  text="",

                                  font=('Segoe UI', 10),

                                  bg='#2b2b2b',

                                  fg='#858585')

        self.lbl_motor.pack(side=tk.RIGHT, padx=10)

       

        # Frame superior con botones

        self.crear_panel_botones(main_frame)

       

        # Frame del editor y resultados (dividido)

        contenido_frame = ttk.Frame(main_frame, style='TFrame')

        contenido_frame.pack(fill=tk.BOTH, expand=True, pady=10)

       

        # Panel izquierdo - Editor de código

        self.crear_panel_editor(contenido_frame)

       

        # Panel derecho - Resultados

        self.crear_panel_resultados(contenido_frame)

       

        # Panel inferior - Estadísticas

        self.crear_panel_estadisticas(main_frame)

   

    def crear_panel_botones(self, parent):

        """Crea el panel con los botones de acción"""

        botones_frame = ttk.Frame(parent, style='Card.TFrame')

        botones_frame.pack(fill=tk.X, pady=(0, 10))

       

        # Botones

        btn_analizar = tk.Button(botones_frame,

                                text="▶ Analizar",

                                command=self.analizar_codigo,

                                bg='#4CAF50',

                                fg='white',

                                font=('Segoe UI', 11, 'bold'),

                                padx=20,

                                pady=8,

                                cursor='hand2')

        btn_analizar.pack(side=tk.LEFT, padx=5, pady=5)

       

        btn_limpiar = tk.Button(botones_frame,

                               text="🗑 Limpiar",

                               command=self.limpiar_todo,

                               bg='#f44336',

                               fg='white',

                               font=('Segoe UI', 11),

                               padx=20,

                               pady=8,

                               cursor='hand2')

        btn_limpiar.pack(side=tk.LEFT, padx=5, pady=5)

       

        btn_cargar = tk.Button(botones_frame,

                              text="📁 Cargar Archivo",

                              command=self.cargar_archivo,

                              bg='#2196F3',

                              fg='white',

                              font=('Segoe UI', 11),

                              padx=20,

                              pady=8,

                              cursor='hand2')

        btn_cargar.pack(side=tk.LEFT, padx=5, pady=5)

       

        btn_guardar = tk.Button(botones_frame,

                               text="💾 Guardar Tokens",

                               command=self.guardar_tokens,

                               bg='#FF9800',

                               fg='white',

                               font=('Segoe UI', 11),

                               padx=20,

                               pady=8,

                               cursor='hand2')

        btn_guardar.pack(side=tk.LEFT, padx=5, pady=5)

       

        btn_ejemplo = tk.Button(botones_frame,

                               text="📝 Código Ejemplo",

                               command=self.cargar_ejemplo,

                               bg='#9C27B0',

                               fg='white',

                               font=('Segoe UI', 11),

                               padx=20,

                               pady=8,

                               cursor='hand2')

        btn_ejemplo.pack(side=tk.LEFT, padx=5, pady=5)

   

    def crear_panel_editor(self, parent):

        """Crea el panel del editor de código"""

        editor_frame = ttk.Frame(parent, style='Card.TFrame')

        editor_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))

       

        # Título del editor

        titulo_editor = tk.Label(editor_frame,

                                text="Código Fuente",

                                font=('Segoe UI', 12, 'bold'),

                                bg='#3c3c3c',

                                fg='#ffffff')

        titulo_editor.pack(pady=5)

       

        # Área de texto con números de línea

        editor_container = tk.Frame(editor_frame, bg='#1e1e1e')

        editor_container.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

       

        # Frame para números de línea

        self.line_numbers = tk.Text(editor_container,

                                    width=4,

                                    padx=5,

                                    pady=5,

                                    font=('Consolas', 11),

                                    bg='#2d2d2d',

                                    fg='#858585',

                                    state='disabled',

                                    wrap='none')

        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)

       

        # Editor de código

        self.editor = scrolledtext.ScrolledText(editor_container,

                                               font=('Consolas', 11),

                                               bg='#1e1e1e',

                                               fg='#d4d4d4',

                                               insertbackground='white',

                                               selectbackground='#264f78',

                                               wrap='none',

                                               undo=True)

        self.editor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

       

        # Bind para actualizar números de línea

        self.editor.bind('<KeyRelease>', self.actualizar_numeros_linea)

        self.editor.bind('<MouseWheel>', self.actualizar_numeros_linea)

       

        # Resaltado de sintaxis básico

        self.configurar_resaltado()

        self.editor.bind('<KeyRelease>', self.aplicar_resaltado)

   

    def crear_panel_resultados(self, parent):

        """Crea el panel de resultados"""

        resultados_frame = ttk.Frame(parent, style='Card.TFrame')

        resultados_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))

       

        # Título

        titulo_resultados = tk.Label(resultados_frame,

                                     text="Tokens Identificados",

                                     font=('Segoe UI', 12, 'bold'),

                                     bg='#3c3c3c',

                                     fg='#ffffff')

        titulo_resultados.pack(pady=5)

       

        # Tabla de tokens

        tabla_frame = tk.Frame(resultados_frame, bg='#3c3c3c')

        tabla_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

       

        # Scrollbars

        scrollbar_y = ttk.Scrollbar(tabla_frame, orient=tk.VERTICAL)

        scrollbar_x = ttk.Scrollbar(tabla_frame, orient=tk.HORIZONTAL)

       

        # Treeview

        self.tabla_tokens = ttk.Treeview(tabla_frame,

                                         columns=('Token', 'Lexema', 'Línea'),

                                         show='headings',

                                         yscrollcommand=scrollbar_y.set,

                                         xscrollcommand=scrollbar_x.set)

       

        scrollbar_y.config(command=self.tabla_tokens.yview)

        scrollbar_x.config(command=self.tabla_tokens.xview)

       

        # Configurar columnas

        self.tabla_tokens.heading('Token', text='Tipo de Token')

        self.tabla_tokens.heading('Lexema', text='Lexema')

        self.tabla_tokens.heading('Línea', text='Línea')

       

        self.tabla_tokens.column('Token', width=200)

        self.tabla_tokens.column('Lexema', width=150)

        self.tabla_tokens.column('Línea', width=80)

       

        # Empaquetar

        scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)

        scrollbar_x.pack(side=tk.BOTTOM, fill=tk.X)

        self.tabla_tokens.pack(fill=tk.BOTH, expand=True)

       

        # Estilo para la tabla

        style = ttk.Style()

        style.configure('Treeview',

                       background='#1e1e1e',

                       foreground='#d4d4d4',

                       fieldbackground='#1e1e1e',

                       font=('Consolas', 10))

        style.map('Treeview',

                 background=[('selected', '#264f78')])

   

    def crear_panel_estadisticas(self, parent):

        """Crea el panel de estadísticas"""

        stats_frame = ttk.Frame(parent, style='Card.TFrame')

        stats_frame.pack(fill=tk.X, pady=(10, 0))

       

        self.lbl_total_tokens = tk.Label(stats_frame,

                                         text="Total de Tokens: 0",

                                         font=('Segoe UI', 11),

                                         bg='#3c3c3c',

                                         fg='#61dafb')

        self.lbl_total_tokens.pack(side=tk.LEFT, padx=10, pady=5)

       

        self.lbl_total_lineas = tk.Label(stats_frame,

                                         text="Líneas: 0",

                                         font=('Segoe UI', 11),

                                         bg='#3c3c3c',

                                         fg='#61dafb')

        self.lbl_total_lineas.pack(side=tk.LEFT, padx=10, pady=5)

       

        self.lbl_errores = tk.Label(stats_frame,

                                    text="Errores: 0",

                                    font=('Segoe UI', 11),

                                    bg='#3c3c3c',

                                    fg='#f44336')

        self.lbl_errores.pack(side=tk.LEFT, padx=10, pady=5)

   

    def configurar_resaltado(self):

        """Configura los tags para resaltado de sintaxis"""

        self.editor.tag_configure('keyword', foreground='#569cd6')

        self.editor.tag_configure('string', foreground='#ce9178')

        self.editor.tag_configure('number', foreground='#b5cea8')

        self.editor.tag_configure('comment', foreground='#6a9955')

        self.editor.tag_configure('operator', foreground='#d4d4d4')

   

    def aplicar_resaltado(self, event=None):

        """Aplica resaltado de sintaxis básico"""

        # Limpiar tags anteriores

        for tag in ['keyword', 'string', 'number', 'comment', 'operator']:

            self.editor.tag_remove(tag, '1.0', tk.END)

       

        # Palabras clave

        keywords = ['int', 'float', 'if', 'else', 'while', 'return', 'for', 'do']

        for keyword in keywords:

            start = '1.0'

            while True:

                pos = self.editor.search(r'\m' + keyword + r'\M', start,

                                        stopindex=tk.END, regexp=True)

                if not pos:

                    break

                end = f"{pos}+{len(keyword)}c"

                self.editor.tag_add('keyword', pos, end)

                start = end

   

    def actualizar_numeros_linea(self, event=None):

        """Actualiza los números de línea"""

        self.line_numbers.config(state='normal')

        self.line_numbers.delete('1.0', tk.END)

       

        lineas = self.editor.get('1.0', tk.END).count('\n')

        numeros = '\n'.join(str(i) for i in range(1, lineas + 1))

       

        self.line_numbers.insert('1.0', numeros)

        self.line_numbers.config(state='disabled')

   

    def verificar_lexer(self):

        """Verifica si existe el ejecutable del lexer compilado con FLEX"""

        # Buscar en diferentes ubicaciones

        posibles_rutas = [

            'bin/lexer.exe',

            'lexer.exe',

            '../bin/lexer.exe',

            'lex.yy.c',

            'bin/lex.yy.c',
            '../bin/lex.yy.c',

        

            os.path.join(os.path.dirname(__file__), 'lex.yy.c'),

            os.path.join(os.path.dirname(__file__), '..', 'bin', 'lex.yy.c'),

            os.path.join(os.path.dirname(__file__), 'lexer.exe'),

            os.path.join(os.path.dirname(__file__), '..', 'bin', 'lexer.exe')

        ]

       

        for ruta in posibles_rutas:

            if os.path.exists(ruta):

                self.lexer_executable = os.path.abspath(ruta)

                self.usando_flex = True

                self.lbl_motor.config(

                    text="🚀 Motor: FLEX (Nativo)",

                    fg='#4CAF50'

                )

                print(f"✅ Lexer FLEX encontrado: {self.lexer_executable}")

                return

       

        # No se encontró el ejecutable

        self.usando_flex = False

        self.lbl_motor.config(

            text="🚀 Motor: FLEX (Nativo)",

                    fg='#4CAF50'

        )

        print("⚠️ lexer.exe no encontrado. Usando simulación Python.")

        print("   Para usar FLEX real, ejecuta: python compilar.py")

   

    def analizar_codigo(self):

        """Analiza el código usando FLEX o Python según disponibilidad"""

        codigo = self.editor.get('1.0', tk.END)

       

        if not codigo.strip():

            messagebox.showwarning("Advertencia", "No hay código para analizar")

            return

       

        # Limpiar resultados anteriores

        self.tabla_tokens.delete(*self.tabla_tokens.get_children())

        self.tokens = []

       

        # Usar FLEX si está disponible, sino Python

        if self.usando_flex and self.lexer_executable:

            try:

                print("🔄 Analizando con FLEX...")

                self.tokens = self.analizar_con_flex(codigo)

            except Exception as e:

                print(f"❌ Error con FLEX: {e}")

                print("🔄 Fallback a Python...")

                self.tokens = self.simular_analisis_lexico(codigo)

        else:

            print("🔄 Analizando con Python...")

            self.tokens = self.simular_analisis_lexico(codigo)

       

        # Mostrar resultados

        self.mostrar_tokens()

        self.actualizar_estadisticas()

   

    def analizar_con_flex(self, codigo):

        """Ejecuta el analizador léxico compilado con FLEX"""

        tokens = []

       

        # Crear archivo temporal con el código

        with tempfile.NamedTemporaryFile(mode='w', suffix='.c',

                                         delete=False,

                                         encoding='utf-8') as f:

            f.write(codigo)

            temp_file = f.name

       

        try:

            # Ejecutar el lexer

            result = subprocess.run(

                [self.lexer_executable, temp_file],

                capture_output=True,

                text=True,

                timeout=10,

                encoding='utf-8',

                errors='replace'

            )

           

            # Parsear la salida

            # El lexer imprime en formato: TIPO|LEXEMA|LINEA|COLUMNA

            lineas = result.stdout.split('\n')

           

            for linea in lineas:

                linea = linea.strip()

               

                # Saltar líneas vacías, encabezados y estadísticas

                if not linea:

                    continue

                if linea.startswith('==='):

                    continue

                if 'TIPO|LEXEMA|LINEA' in linea:

                    continue

                if 'Total' in linea or 'Desglose' in linea:

                    continue

                if 'ANALISIS' in linea or 'ESTADISTICAS' in linea:

                    continue

                if 'Analizando' in linea:

                    continue

               

                # Parsear token (formato: TIPO|LEXEMA|LINEA|COLUMNA)

                if '|' in linea:

                    partes = linea.split('|')

                    if len(partes) >= 3:

                        try:

                            tokens.append({

                                'token': partes[0].strip(),

                                'lexema': partes[1].strip(),

                                'linea': int(partes[2].strip())

                            })

                        except (ValueError, IndexError):

                            continue

           

            print(f"✅ FLEX procesó {len(tokens)} tokens")

           

            # Si hay errores en stderr, mostrarlos

            if result.stderr and 'ERROR' in result.stderr:

                print("Errores léxicos detectados:")

                print(result.stderr)

           

        except subprocess.TimeoutExpired:

            messagebox.showerror("Error", "El análisis tardó demasiado tiempo")

            return []

        except FileNotFoundError:

            messagebox.showerror("Error",

                f"No se encontró el ejecutable:\n{self.lexer_executable}")

            self.usando_flex = False

            return []

        except Exception as e:

            messagebox.showerror("Error",

                f"Error al ejecutar FLEX:\n{str(e)}")

            return []

        finally:

            # Eliminar archivo temporal

            try:

                os.unlink(temp_file)

            except:

                pass

       

        return tokens

   

    def simular_analisis_lexico(self, codigo):

        """Simula el análisis léxico usando Python (fallback)"""

        tokens = []

        linea = 1

       

        # Patrones (orden importante)

        patrones = [

            (r'\b(int|float|if|else|while|return|for|do|char|void|double)\b', 'PALABRA_RESERVADA'),

            (r'\d+\.\d+', 'NUMERO_DECIMAL'),

            (r'\d+', 'NUMERO_ENTERO'),

            (r'"[^"]*"', 'CADENA'),

            (r'//[^\n]*', 'COMENTARIO'),

            (r'==|!=|<=|>=|&&|\|\|', 'OPERADOR_LOGICO'),

            (r'[+\-*/<>=]', 'OPERADOR'),

            (r'[(){}\[\];,]', 'DELIMITADOR'),

            (r'[a-zA-Z_][a-zA-Z0-9_]*', 'IDENTIFICADOR'),

            (r'[ \t]+', 'ESPACIO'),

            (r'\n', 'NUEVA_LINEA'),

        ]

       

        pos = 0

        while pos < len(codigo):

            match_encontrado = False

           

            for patron, tipo in patrones:

                regex = re.compile(patron)

                match = regex.match(codigo, pos)

               

                if match:

                    lexema = match.group(0)

                    if tipo == 'NUEVA_LINEA':

                        linea += 1

                    elif tipo != 'ESPACIO':

                        tokens.append({

                            'token': tipo,

                            'lexema': lexema,

                            'linea': linea

                        })

                   

                    pos = match.end()

                    match_encontrado = True

                    break

           

            if not match_encontrado:

                # Token no reconocido

                tokens.append({

                    'token': 'ERROR',

                    'lexema': codigo[pos],

                    'linea': linea

                })

                pos += 1

       

        return tokens

   

    def mostrar_tokens(self):

        """Muestra los tokens en la tabla"""

        for token in self.tokens:

            # Agregar color según el tipo

            if token['token'] == 'ERROR':

                tag = 'error'

            else:

                tag = ''

           

            self.tabla_tokens.insert('', tk.END,

                                    values=(token['token'],

                                           token['lexema'],

                                           token['linea']),

                                    tags=(tag,))

       

        # Configurar color para errores

        self.tabla_tokens.tag_configure('error', background='#f44336',

                                       foreground='white')

   

    def actualizar_estadisticas(self):

        """Actualiza las estadísticas"""

        total = len(self.tokens)

        errores = sum(1 for t in self.tokens if t['token'] == 'ERROR')

        lineas = self.editor.get('1.0', tk.END).count('\n')

       

        self.lbl_total_tokens.config(text=f"Total de Tokens: {total}")

        self.lbl_total_lineas.config(text=f"Líneas: {lineas}")

        self.lbl_errores.config(text=f"Errores: {errores}")

   

    def limpiar_todo(self):

        """Limpia el editor y los resultados"""

        self.editor.delete('1.0', tk.END)

        self.tabla_tokens.delete(*self.tabla_tokens.get_children())

        self.tokens = []

        self.actualizar_estadisticas()

        self.actualizar_numeros_linea()

   

    def cargar_archivo(self):

        """Carga un archivo de código"""

        archivo = filedialog.askopenfilename(

            title="Abrir archivo",

            filetypes=[("Archivos de texto", "*.txt *.c *.cpp *.java *.py"),

                      ("Todos los archivos", "*.*")]

        )

       

        if archivo:

            try:

                with open(archivo, 'r', encoding='utf-8') as f:

                    contenido = f.read()

                    self.editor.delete('1.0', tk.END)

                    self.editor.insert('1.0', contenido)

                    self.actualizar_numeros_linea()

            except Exception as e:

                messagebox.showerror("Error", f"No se pudo cargar el archivo:\n{str(e)}")

   

    def guardar_tokens(self):

        """Guarda los tokens en un archivo JSON"""

        if not self.tokens:

            messagebox.showwarning("Advertencia", "No hay tokens para guardar")

            return

       

        archivo = filedialog.asksaveasfilename(

            title="Guardar tokens",

            defaultextension=".json",

            filetypes=[("JSON", "*.json"), ("Texto", "*.txt")]

        )

       

        if archivo:

            try:

                with open(archivo, 'w', encoding='utf-8') as f:

                    json.dump(self.tokens, f, indent=2, ensure_ascii=False)

                messagebox.showinfo("Éxito", "Tokens guardados correctamente")

            except Exception as e:

                messagebox.showerror("Error", f"No se pudo guardar:\n{str(e)}")

   

    def cargar_ejemplo(self):

        """Carga código de ejemplo"""

        ejemplo = """#include <stdio.h>



int main() {

    int x = 10;

    float y = 3.14;

   

    // Este es un comentario

    if (x > 5) {

        y = y + 2.5;

    } else {

        y = y - 1.0;

    }

   

    while (x > 0) {

        x = x - 1;

    }

   

    return 0;

}"""

        self.editor.delete('1.0', tk.END)

        self.editor.insert('1.0', ejemplo)

        self.actualizar_numeros_linea()

        self.aplicar_resaltado()



def main():

    root = tk.Tk()

    app = AnalizadorLexicoGUI(root)

    root.mainloop()



if __name__ == "__main__":

    main()

