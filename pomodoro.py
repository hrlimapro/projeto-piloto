import time
from persistencia import salvar_ciclo_concluido

class PomodoroTimer:
    def __init__(self):
        # Tempos padrão em segundos 
        self.tempo_foco = 25 * 60
        self.tempo_pausa_curta = 5 * 60
        self.tempo_pausa_longa = 15 * 60
        
        # Estado inicial
        self.estado_atual = "Foco" 
        self.tempo_restante = self.tempo_foco
        self.rodando = False
        self.ciclos_completos = 0

    def iniciar(self):
        self.rodando = True

    def pausar(self):
        self.rodando = False

    def resetar(self):
        self.pausar()
        if self.estado_atual == "Foco":
            self.tempo_restante = self.tempo_foco
        elif self.estado_atual == "Pausa Curta":
            self.tempo_restante = self.tempo_pausa_curta
        else:
            self.tempo_restante = self.tempo_pausa_longa

    def transicao_de_estado(self):
        """Lógica que decide qual é a próxima fase quando o tempo zera"""
        if self.estado_atual == "Foco":
            self.ciclos_completos += 1

            # SALVA O CICLO NO JSON!
            salvar_ciclo_concluido("Foco")
            
            # A cada 4 focos, pausa longa. Se não, pausa curta.
            if self.ciclos_completos % 4 == 0:
                self.estado_atual = "Pausa Longa"
                self.tempo_restante = self.tempo_pausa_longa
            else:
                self.estado_atual = "Pausa Curta"
                self.tempo_restante = self.tempo_pausa_curta
                
        else:
            # Se estava em qualquer pausa, volta para o Foco
            self.estado_atual = "Foco"
            self.tempo_restante = self.tempo_foco
            
        self.pausar() # Pausa o timer esperando o usuário dar "Iniciar" de novo

    def tick(self):
        """Método que será chamado a cada 1 segundo"""
        if self.rodando and self.tempo_restante > 0:
            self.tempo_restante -= 1
            
        elif self.rodando and self.tempo_restante <= 0:
            self.transicao_de_estado()

    def get_tempo_formatado(self):
        minutos = self.tempo_restante // 60
        segundos = self.tempo_restante % 60
        return f"{minutos:02d}:{segundos:02d}"


# ==========================================
# ÁREA DE TESTES NO TERMINAL (SIMULAÇÃO)
# ==========================================
if __name__ == "__main__":
    print("--- INICIANDO TESTE DO MOTOR DO POMODORO ---")
    timer = PomodoroTimer()
    
    # Vamos "roubar" no tempo de foco para testar rápido (deixar só 3 segundos)
    timer.tempo_foco = 3
    timer.tempo_pausa_curta = 2
    timer.resetar() # Aplica os novos tempos
    
    timer.iniciar()
    
    # Simula o passar de 10 segundos
    for i in range(10):
        timer.tick()
        print(f"Estado: {timer.estado_atual} | Tempo: {timer.get_tempo_formatado()} | Rodando: {timer.rodando}")
        
        # Se o timer pausou (porque zerou e trocou de estado), a gente manda iniciar de novo
        if not timer.rodando:
            print("\n>>> TEMPO ZEROU! TROCANDO DE ESTADO E REINICIANDO AUTOMATICAMENTE <<<\n")
            timer.iniciar()
            
        time.sleep(0.5) # Pausa meio segundo real só pra você conseguir ler no terminal