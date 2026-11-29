from raylibpy import *
import banco

# indicide do livro que vai editar
def criar_estado(indice):
    livros = banco.listar()
    livro = livros[indice] # pega o dicionario do livro (titulo, autor, etc)

    return {
        "indice_livro": indice, # guarda o índice
        "campo_ativo": None,
        "campos": {
            "titulo": livro["titulo"],
            "autor": livro["autor"],
            "editora": livro["editora"],
            "ano": str(livro["ano"]) # converte para string para aparecer na tela
        },
        "save_Rec": Rectangle(500, 380, 120, 40),
        "voltar_Rec": Rectangle(200, 380, 120, 40),
        "rects": {
            "titulo": Rectangle(200, 100, 400, 40),
            "autor": Rectangle(200, 170, 400, 40),
            "editora": Rectangle(200, 240, 400, 40),
            "ano": Rectangle(200, 310, 400, 40)
        }
    }

def update_editar(state):
    mouse_pos = get_mouse_position()

    if is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
        # checa se clicou em voltar
        if check_collision_point_rec(mouse_pos, state["voltar_Rec"]):
            return True # avisa o main para trocar de tela

        # checa se clicou em algum campo
        state["campo_ativo"] = None
        for nome, rect in state["rects"].items():
            if check_collision_point_rec(mouse_pos, rect):
                state["campo_ativo"] = nome
                break

        # checa se clicou em salvar
        if check_collision_point_rec(mouse_pos, state["save_Rec"]):
            if state["campos"]["titulo"].strip():
                ano_str = state["campos"]["ano"].strip()
                ano_num = int(ano_str) if ano_str.isdigit() else 0

                # chama update do banco
                banco.update(state["indice_livro"], {
                    "titulo": state["campos"]["titulo"].strip(),
                    "autor": state["campos"]["autor"].strip(),
                    "editora": state["campos"]["editora"].strip(),
                    "ano": ano_num
                })
                return True # se salvou, volta pro menu

    # digitação (mesma coisa da tela de cadastro)
    if state["campo_ativo"] is not None:
        campo = state["campo_ativo"]
        char = get_char_pressed()

        if char > 0:
            if campo == "ano" and not chr(char).isdigit():
                pass
            else:
                state["campos"][campo] += chr(char)

        if is_key_pressed(KEY_BACKSPACE) and len(state["campos"][campo]) > 0:
            state["campos"][campo] = state["campos"][campo][:-1]

        if is_key_pressed(KEY_ENTER) or is_key_pressed(KEY_ESCAPE):
            state["campo_ativo"] = None

    return False

def draw_editar(state):
    # mesma coisa do draw_cadastro
    draw_text("EDITAR LIVRO", 300, 30, 30, DARKGRAY)

    for nome, rect in state["rects"].items():
        draw_text(nome.capitalize() + ":", int(rect.x), int(rect.y) - 25, 20, BLACK)
        cor_fundo = WHITE if state["campo_ativo"] == nome else LIGHTGRAY
        draw_rectangle_rec(rect, cor_fundo)
        draw_rectangle_lines(int(rect.x), int(rect.y), int(rect.width), int(rect.height), BLACK)
        draw_text(state["campos"][nome], int(rect.x) + 10, int(rect.y) + 10, 20, BLACK)

        if state["campo_ativo"] == nome and int(get_time() * 2) % 2 == 0:
            cursor_x = int(rect.x) + 10 + measure_text(state["campos"][nome], 20)
            draw_text("|", cursor_x, int(rect.y) + 10, 20, BLACK)

    draw_rectangle_rec(state["save_Rec"], GREEN)
    draw_text("Salvar", int(state["save_Rec"].x) + 10, int(state["save_Rec"].y) + 10, 20, WHITE)

    draw_rectangle_rec(state["voltar_Rec"], RED)
    draw_text("Voltar", int(state["voltar_Rec"].x) + 10, int(state["voltar_Rec"].y) + 10, 20, WHITE)
