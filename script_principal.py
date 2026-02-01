"""
script_principal.py
Sistema de Gerenciamento de Tarefas com Controle de Versão Simulado
Autor: [Seu Nome]
Disciplina: Gerenciamento de Configuração - Projeto de Software Avançado

Descrição:
Este script simula um sistema de tarefas com operações básicas de CRUD,
além de um controle de versão simplificado para os registros.
Cada modificação gera um "commit" simbólico no histórico.
"""

import json
import os
from datetime import datetime

# Nome do arquivo de dados
DATA_FILE = "tarefas.json"
HISTORY_FILE = "historico_tarefas.log"

class SistemaTarefas:
    def __init__(self):
        self.tarefas = self.carregar_tarefas()
        self.historico = []

    def carregar_tarefas(self):
        """Carrega tarefas do arquivo JSON se existir."""
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def salvar_tarefas(self, mensagem_commit="Sem mensagem"):
        """Salva as tarefas no arquivo JSON e registra no histórico."""
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.tarefas, f, indent=4, ensure_ascii=False)
        
        # Registrar no histórico
        registro = {
            "timestamp": datetime.now().isoformat(),
            "commit_msg": mensagem_commit,
            "total_tarefas": len(self.tarefas)
        }
        self.historico.append(registro)
        
        with open(HISTORY_FILE, "a", encoding="utf-8") as hf:
            hf.write(f"[{registro['timestamp']}] {mensagem_commit} | Tarefas: {registro['total_tarefas']}\n")
        
        print(f"✓ Tarefas salvas. Commit: '{mensagem_commit}'")

    def adicionar_tarefa(self, titulo, descricao="", responsavel=""):
        """Adiciona uma nova tarefa ao sistema."""
        nova_tarefa = {
            "id": len(self.tarefas) + 1,
            "titulo": titulo,
            "descricao": descricao,
            "responsavel": responsavel,
            "status": "Pendente",
            "data_criacao": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "data_modificacao": None
        }
        self.tarefas.append(nova_tarefa)
        self.salvar_tarefas(f"Adicionada tarefa: '{titulo}'")
        return nova_tarefa

    def listar_tarefas(self):
        """Lista todas as tarefas com formatação."""
        if not self.tarefas:
            print("\n📭 Nenhuma tarefa cadastrada.")
            return
        
        print("\n📋 LISTA DE TAREFAS:")
        for tarefa in self.tarefas:
            print(f"\n  ID: {tarefa['id']}")
            print(f"  Título: {tarefa['titulo']}")
            print(f"  Responsável: {tarefa['responsavel']}")
            print(f"  Status: {tarefa['status']}")
            print(f"  Criada em: {tarefa['data_criacao']}")
            if tarefa.get('data_modificacao'):
                print(f"  Modificada em: {tarefa['data_modificacao']}")

    def atualizar_status(self, id_tarefa, novo_status):
        """Atualiza o status de uma tarefa."""
        for tarefa in self.tarefas:
            if tarefa["id"] == id_tarefa:
                tarefa["status"] = novo_status
                tarefa["data_modificacao"] = datetime.now().strftime("%d/%m/%Y %H:%M")
                self.salvar_tarefas(f"Status atualizado: Tarefa {id_tarefa} -> {novo_status}")
                print(f"✓ Tarefa {id_tarefa} atualizada para '{novo_status}'")
                return
        print(f"✗ Tarefa com ID {id_tarefa} não encontrada.")

    def exibir_historico(self):
        """Exibe o histórico de alterações (commits simulados)."""
        if not os.path.exists(HISTORY_FILE):
            print("\n📜 Nenhum histórico registrado.")
            return
        
        print("\n📜 HISTÓRICO DE ALTERAÇÕES:")
        with open(HISTORY_FILE, "r", encoding="utf-8") as hf:
            for linha in hf:
                print(f"  {linha.strip()}")

    def estatisticas(self):
        """Exibe estatísticas do projeto."""
        status_count = {}
        for tarefa in self.tarefas:
            status = tarefa["status"]
            status_count[status] = status_count.get(status, 0) + 1
        
        print("\n📊 ESTATÍSTICAS DO PROJETO:")
        print(f"  Total de tarefas: {len(self.tarefas)}")
        for status, qtd in status_count.items():
            print(f"  {status}: {qtd}")
        
        # Simulação de "branch" atual
        print(f"  Branch atual: main")
        print(f"  Última atualização: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

def main():
    """Função principal do sistema."""
    sistema = SistemaTarefas()
    
    print("\n" + "="*60)
    print("SISTEMA DE GERENCIAMENTO DE TAREFAS (SCM SIMULADO)")
    print("="*60)
    print("🔧 Este projeto faz parte da aula prática de")
    print("   Gerenciamento de Configuração - Git e GitHub")
    print("="*60)
    
    # Adiciona algumas tarefas iniciais se o sistema estiver vazio
    if not sistema.tarefas:
        sistema.adicionar_tarefa("Configurar repositório Git", "Criar e clonar repositório no GitHub", "Dev")
        sistema.adicionar_tarefa("Implementar script principal", "Desenvolver código Python com CRUD", "Dev")
        sistema.adicionar_tarefa("Documentar README", "Escrever documentação do projeto", "Tech Writer")
    
    while True:
        print("\n" + "-"*40)
        print("MENU PRINCIPAL")
        print("-"*40)
        print("1. Listar tarefas")
        print("2. Adicionar nova tarefa")
        print("3. Atualizar status de tarefa")
        print("4. Ver histórico de alterações")
        print("5. Estatísticas do projeto")
        print("6. Sair")
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == "1":
            sistema.listar_tarefas()
        elif opcao == "2":
            titulo = input("Título da tarefa: ")
            descricao = input("Descrição (opcional): ")
            responsavel = input("Responsável: ")
            sistema.adicionar_tarefa(titulo, descricao, responsavel)
        elif opcao == "3":
            try:
                id_tarefa = int(input("ID da tarefa: "))
                novo_status = input("Novo status (ex: Em andamento, Concluída): ")
                sistema.atualizar_status(id_tarefa, novo_status)
            except ValueError:
                print("✗ ID deve ser um número.")
        elif opcao == "4":
            sistema.exibir_historico()
        elif opcao == "5":
            sistema.estatisticas()
        elif opcao == "6":
            print("\n💾 Salvando alterações finais...")
            sistema.salvar_tarefas("Commit final antes de sair")
            print("\n👋 Sistema encerrado. Até mais!")
            break
        else:
            print("✗ Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()