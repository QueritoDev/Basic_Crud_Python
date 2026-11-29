from raylibpy import *
import crud_antigo
import tela_cadastro
import tela_menu
import tela_editar
import tela_listar


def main():
    # INIT
    init_window(800, 450, "Biblioteca")
    set_target_fps(60)

    state_menu = tela_menu.criar_estado()
    state_listar = tela_listar.criar_estado()
    state_cadastro = tela_cadastro.criar_estado()
    state_editar = None # so existe quando for editar
    
    tela_atual = "main_menu"

    while not window_should_close():

        if tela_atual == "main_menu":
            proxima_tela = tela_menu.update_menu(state_menu)
            if proxima_tela: tela_atual = proxima_tela

        elif tela_atual == "cadastro":
            if tela_cadastro.update_cadastro(state_cadastro) == True: #clicou em voltar
                tela_atual = "main_menu"
        elif tela_atual == "listar":
            resultado = tela_listar.update_listar(state_listar)

            if resultado == True: # clicou em voltar
                tela_atual = "main_menu"
            elif type(resultado) == tuple and resultado[0] == "editar":
                # cria o state de editar baseado no índice que veio da lista
                state_editar = tela_editar.criar_estado(resultado[1])
                tela_atual = "editar"

        elif tela_atual == "editar":
            if tela_editar.update_editar(state_editar) == True:
                # depois de editar, volta pra lista
                tela_atual = "listar"
        elif tela_atual == "sair":
            break

        # DRAW
        begin_drawing()
        clear_background(GRAY)
        if tela_atual == "main_menu":
            tela_menu.draw_menu(state_menu)
        elif tela_atual == "cadastro":
            tela_cadastro.draw_cadastro(state_cadastro)
        elif tela_atual == "listar":
            tela_listar.draw_listar(state_listar)
        elif tela_atual == "editar":
            tela_editar.draw_editar(state_editar)

        end_drawing()
    
    # UNLOAD
    close_window()

if __name__ == '__main__':
    main()
