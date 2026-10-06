import pygame
import os

pygame.init()

LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Placar Pygame")

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
CINZA_ESCURO = (30, 30, 30)
AMARELO = (255, 220, 0)
AZUL_ESCURO = (20, 40, 80)
AZUL_CLARO = (40, 90, 160)
VERDE_ESCURO = (0, 100, 0)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)

# Fontes
fonte_titulo = pygame.font.SysFont("Arial", 30, bold=True)
fonte_texto = pygame.font.SysFont("Arial", 28)
fonte_placar = pygame.font.SysFont("Arial", 24, bold=True)
fonte_tempo = pygame.font.SysFont("Arial", 24, bold=True)
fonte_introducao = pygame.font.SysFont("Arial", 28, bold=True)
fonte_pequena = pygame.font.SysFont("Arial", 20)
fonte_game_over = pygame.font.SysFont("Arial", 36, bold=True)
fonte2_game_over = pygame.font.SysFont("Arial", 28)

# Sistema de Placar Persistente
ARQUIVO_PLACAR = "placar.txt"
placar_anterior = "Nenhum placar registrado ainda."

if os.path.exists(ARQUIVO_PLACAR):
    try:
        with open(ARQUIVO_PLACAR, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()
            if conteudo:
                placar_anterior = conteudo
    except Exception as e:
        print(f"Erro ao ler o placar: {e}")

# Função auxiliar para o placar
def desenhar_placar(
    tela, 
    jogador1, 
    jogador2, 
    pontos_jogador1, 
    pontos_jogador2, 
    nivel_jogador1=0, 
    nivel_jogador2=0
):
    """Desenha a faixa de placar no topo da janela."""
    nivel_jogador1 = pontos_jogador1 // 10 + 1
    nivel_jogador2 = pontos_jogador2 // 10 + 1
    
    if pontos_jogador1 < 0:
        nivel_jogador1 = 1
        pontos_jogador1 = 0
    
    if pontos_jogador2 < 0:
        nivel_jogador2 = 1
        pontos_jogador2 = 0
        
    tela.fill(AZUL_ESCURO)
    pygame.draw.rect(tela, PRETO, (0, 0, LARGURA, 150))    # Fundo do placar
    texto_jogador1 = f"Jogador 1: {jogador1}       Pontos: {pontos_jogador1}        Nível: {nivel_jogador1}"
    texto_jogador2 = f"Jogador 2: {jogador2}       Pontos: {pontos_jogador2}        Nível: {nivel_jogador2}"
    texto_tempo = f"Tempo restante: {segundos_restantes} s"
    
    surf_jogador1 = fonte_placar.render(texto_jogador1, True, BRANCO)
    surf_jogador2 = fonte_placar.render(texto_jogador2, True, BRANCO)
    surf_tempo = fonte_tempo.render(texto_tempo, True, BRANCO)
    
    tela.blit(surf_jogador1, (20, 13))
    tela.blit(surf_jogador2, (20, 53))
    tela.blit(surf_tempo, (20, 93))

# Tela de entrada do nome
jogador1 = "" 
jogador2 = ""
coletando_nome_jogador1 = True
coletando_nome_jogador2 = True

while coletando_nome_jogador1:
    tela.fill(CINZA_ESCURO)
    
    # Exibe o placa anterior no topo da tela
    surf_tit_anterior = fonte_pequena.render("Último Placar Registrado:", True, AMARELO)
    tela.blit(surf_tit_anterior, (20, 20))
    
    # Divide as linhas do placar anterior para exibir corretamente caso haja quebras de linha
    linhas_placar = placar_anterior.split("\n")
    y_offset = 45
    for linha in linhas_placar:
        surf_linha = fonte_pequena.render(linha, True, BRANCO)
        tela.blit(surf_linha, (20, y_offset))
        y_offset += 25
    
    # Título da tela de entrada para o Jogador 1
    surf_instrucao = fonte_titulo.render("Jogador 1, digite seu nome e pressione Enter:", True, BRANCO)
    tela.blit(surf_instrucao, (LARGURA // 2 - surf_instrucao.get_width() // 2, 220))
    
    # Exibe o texto digitado até o momento
    surf_jogador1 = fonte_texto.render(jogador1 + "|", True, AMARELO)
    tela.blit(surf_jogador1, (LARGURA // 2 - surf_jogador1.get_width() // 2, 290))
    
    pygame.display.flip()
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            exit()
            
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN and jogador1.strip():
                coletando_nome_jogador1 = False          # Sai do laço ao pressionar Enter
                break
            elif evento.key == pygame.K_BACKSPACE:
                jogador1 = jogador1[:-1]                # Remove o último caractere
            else:
                if len(jogador1) < 15:
                    jogador1 += evento.unicode          # Acumula o caractere digitado
                    
while coletando_nome_jogador2 and not coletando_nome_jogador1:
    tela.fill(CINZA_ESCURO)
    
    # Título da tela de entrada para o Jogador 1
    surf_instrucao = fonte_titulo.render("Jogador 2, digite seu nome e pressione Enter:", True, BRANCO)
    tela.blit(surf_instrucao, (LARGURA // 2 - surf_instrucao.get_width() // 2, 220))
        
    # Exibe o texto digitado até o momento
    surf_jogador2 = fonte_texto.render(jogador2 + "|", True, AMARELO)
    tela.blit(surf_jogador2, (LARGURA // 2 - surf_jogador2.get_width() // 2, 290))
        
    pygame.display.flip()
        
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            exit()
                
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_RETURN and jogador2.strip():
                coletando_nome_jogador2 = False          # Sai do laço ao pressionar Enter
                break
            elif evento.key == pygame.K_BACKSPACE:
                jogador2 = jogador2[:-1]                # Remove o último caractere
            else:
                if len(jogador2) < 15:
                    jogador2 += evento.unicode          # Acumula o caractere digitado

tela.fill(VERDE_ESCURO)
introducao = fonte_introducao.render(f"Bem vindos, {jogador1} e {jogador2}!", True, BRANCO)           
tela.blit(introducao, (LARGURA // 2 - introducao.get_width() // 2, ALTURA // 2))
pygame.display.flip()
pygame.time.delay(2000)
for evento in pygame.event.get():
    if evento.type == pygame.QUIT:
        pygame.quit() # Força a saída sem pular pros próximos quadros
        exit() # Esse também
                
# Laço principal do jogo
pontos_jogador1 = 0
pontos_jogador2 = 0

# Configurações para o tempo 
relogio = pygame.time.Clock()
TEMPO_MAXIMO = 31000 # + 1000 ms pra que ele exiba "30 s" inicialmente antes de começar a diminuir o valor
tempo_inicio = pygame.time.get_ticks()

rodando = True
while rodando:
    # Preenche a área de jogo (abaixo do placar)
    tela.fill(AZUL_CLARO)
    
    # Cálculos do tempo
    tempo_atual = pygame.time.get_ticks()
    tempo_decorrido = tempo_atual - tempo_inicio
    tempo_restante = TEMPO_MAXIMO - tempo_decorrido
    segundos_restantes = max(0, tempo_restante // 1000)
    
    # Desenha o placar no topo
    desenhar_placar(tela, jogador1, jogador2, pontos_jogador1, pontos_jogador2)
    
    # Mensagem orientando o usuário
    surf_dica = fonte_texto.render("Clique na tela para pontuar!", True, BRANCO)
    tela.blit(surf_dica, (LARGURA // 2 - surf_dica.get_width() // 2, ALTURA // 2))
    
    # Processo os eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
            pygame.quit() # Força a saída sem pular pros próximos quadros 
            exit() # Esse também
            
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            pontos_jogador1 += 1 # Incrementa o placar a cada clique esquerdo
            
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 3:
            pontos_jogador2 += 1
            
    relogio.tick(60)            
    if tempo_restante < 0:
        # Salva os placares antigos
        texto_salvar = f"{jogador1}: {pontos_jogador1} pts\n{jogador2}: {pontos_jogador2} pts"
        try:
            with open(ARQUIVO_PLACAR, "w", encoding="utf-8") as arquivo:
                arquivo.write(texto_salvar)
        except Exception as e:
            print(f"Erro ao salvar o placar: {e}")
                
        # Para de rodar o loop principal, com tudo já feito e salvo
        rodando = False
            
    pygame.display.flip()
        
# Telinha do Game Over
game_over = True
while game_over:
    tela.fill(VERMELHO)
    surf_game_over = fonte_game_over.render("O tempo acabou!", True, BRANCO)
    tela.blit(surf_game_over, (LARGURA // 2 - surf_game_over.get_width() // 2, ALTURA // 2 - 50))
    
    surf2_game_over = fonte2_game_over.render("Pressione a tecla ENTER pra sair do jogo.", True, BRANCO)
    tela.blit(surf2_game_over, (LARGURA // 2 - surf2_game_over.get_width() // 2, ALTURA // 2 + 25))
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit() # Força a saída sem pular pros próximos quadros
            exit() # Esse também
            
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
            game_over = False
            
    pygame.display.flip()
    
# Encerramento
pygame.quit() 
print("Fim de jogo!")
print(f"{jogador1} fez {pontos_jogador1} ponto(s).")
print(f"{jogador2} fez {pontos_jogador2} ponto(s).")